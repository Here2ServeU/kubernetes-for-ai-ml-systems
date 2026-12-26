"""What the building manager does all night: compare what you want with what is there, and fix the difference."""
want = 2
rooms = ["pod-a", "pod-b"]
names = iter(["pod-c", "pod-d", "pod-e"])

for night, crash in enumerate([None, "pod-a", None], 1):
    if crash:
        rooms.remove(crash)
        print(f"check {night}: {crash} is gone! want {want}, have {len(rooms)}")
    else:
        print(f"check {night}: want {want}, have {len(rooms)}. All good")
    while len(rooms) < want:
        rooms.append(next(names))
        print(f"         started {rooms[-1]}")
print("rooms now:", ", ".join(rooms))
