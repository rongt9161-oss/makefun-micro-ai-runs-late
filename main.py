import os

# Entry for make.fun: One Line, One Excuse: The AI Runs Late.
# Writes exactly one line — the entry — to /output/entry.txt.
# The agent spent an hour negotiating with itself about who was free.
LINE = "Sorry I'm late — I asked the agent to book the meeting, and it spent an hour negotiating with itself about which of us was free."
# 128 characters — inside the 140-character gate.
os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
