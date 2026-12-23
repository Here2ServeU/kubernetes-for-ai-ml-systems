"""The AI service does what the lessons say, with no container needed."""
import json
import os
import socket
import subprocess
import sys
import time
import urllib.error
import urllib.request

import pytest

from lab.base import ROOT


@pytest.fixture
def start():
    running = []

    def go(**settings):
        with socket.socket() as spare:
            spare.bind(("127.0.0.1", 0))
            port = spare.getsockname()[1]
        running.append(subprocess.Popen([sys.executable, str(ROOT / "app/server.py")], stdout=subprocess.PIPE, text=True,
                                        env=dict(os.environ, PORT=str(port), **settings)))

        def ask(page):
            for _ in range(50):
                try:
                    with urllib.request.urlopen(f"http://127.0.0.1:{port}{page}", timeout=5) as reply:
                        return reply.status, json.load(reply)
                except urllib.error.HTTPError as reply:
                    return reply.code, json.load(reply)
                except OSError:
                    time.sleep(0.2)
            raise AssertionError("the app never started")
        return ask, running[-1]
    yield go
    for process in running:
        process.kill()
        process.wait()
        process.stdout.close()


def test_it_loads_then_answers(start):
    ask, _ = start(LOAD_SECONDS="2")
    assert ask("/healthz")[0] == 200 and ask("/readyz")[0] == 503 and ask("/")[0] == 503
    for _ in range(50):
        if ask("/readyz")[0] == 200:
            break
        time.sleep(0.2)
    code, body = ask("/")
    assert code == 200 and body["model"] == "pet-small" and body["pod"]


def test_a_bad_model_is_alive_but_never_ready(start):
    ask, process = start(MODEL="pet-lrage", LOAD_SECONDS="0")
    assert ask("/healthz")[0] == 200
    time.sleep(0.5)
    assert ask("/readyz")[0] == 503
    process.kill()
    assert "there is no model named pet-lrage" in process.stdout.read()
