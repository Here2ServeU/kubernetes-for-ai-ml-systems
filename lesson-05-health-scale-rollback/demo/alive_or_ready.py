"""One Pod, second by second. The model takes 4 seconds to load."""
LOAD = 4
for second in range(0, 7, 2):
    ready = second >= LOAD
    print(f"second {second}: alive yes, ready {'yes -> gets visitors' if ready else 'no  -> no visitors yet'}")
