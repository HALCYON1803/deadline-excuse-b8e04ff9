import os

LINE = "Finished at 9. My laptop updated for 3 hours instead."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE + "\n")
