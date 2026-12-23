"""How the autoscaler picks a number: Pods now x how busy they are / how busy you want them, rounded up."""
import math

TARGET, LOW, HIGH = 50, 2, 6
pods = 2
for busy in (40, 90, 95, 20):
    wanted = min(HIGH, max(LOW, math.ceil(pods * busy / TARGET)))
    print(f"{pods} Pods at {busy}% busy -> {wanted} Pods")
    pods = wanted
