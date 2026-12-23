"""A spot machine is taken back after 50 minutes. What happens to a 60-minute job?"""
for job, saves in [("no saves", None), ("saves every 10 minutes", 10)]:
    lost = 50 if saves is None else 50 % saves
    print(f"{job}: loses {lost} minutes of work, then needs {60 - 50 + lost} more")
