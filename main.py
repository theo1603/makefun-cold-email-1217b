import os

TEXT = (
    "Formula: [Name], quick idea for [specific trigger]: "
    "[peer] [result, timeframe] — send the [time] breakdown?\n"
    "Example: Maya, quick idea for Acme's 14 sales openings: "
    "Ramp cut ramp time 31% in 60 days — send the 2-min breakdown?"
)

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(TEXT)
