"""Which way to build your own cluster? Answer two questions."""
for machine, small, team in [("a mini computer in a shop", True, False), ("ten servers in a data center", False, True)]:
    print(f"{machine}: {'k3s' if small and not team else 'kubeadm'}")
