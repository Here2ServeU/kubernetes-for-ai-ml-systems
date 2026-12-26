"""How a claim finds its volume. All three things must match."""
VOLUME = {"class": "models", "gb": 5, "mode": "ReadWriteOnce"}
CLAIMS = {"good claim": {"class": "models", "gb": 5, "mode": "ReadWriteOnce"},
          "wrong class": {"class": "modles", "gb": 5, "mode": "ReadWriteOnce"},
          "too big": {"class": "models", "gb": 50, "mode": "ReadWriteOnce"}}

for name, claim in CLAIMS.items():
    ok = claim["class"] == VOLUME["class"] and claim["mode"] == VOLUME["mode"] and claim["gb"] <= VOLUME["gb"]
    print(f"{name:11} -> {'Bound' if ok else 'Pending'}")
