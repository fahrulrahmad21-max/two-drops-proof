LINE = "Thank you for leaving two drops: just enough coffee to prove the pot works, and just little enough to make the next person do your job."
import os
os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
