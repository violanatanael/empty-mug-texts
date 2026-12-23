import os

# Specificity first, punchline last: the threat lands on "boss".
LINE = (
    "It's 3:02 p.m. and I've held nothing but your 9 a.m. optimism. "
    "Refill me before I start forwarding your drafts to your boss."
)

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
os.chmod("/output/entry.txt", 0o644)
