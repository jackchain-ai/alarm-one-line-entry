import os
os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write("Snooze. Nine minutes, and this time I mean it, unlike the last six nines, which were rehearsals.\n")
