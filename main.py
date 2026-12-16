import os
os.makedirs("/output", exist_ok=True)
line = "National Leftover Day: eat yesterday's best bite first, standing by the fridge, no reheating allowed."
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(line)
print(line)
