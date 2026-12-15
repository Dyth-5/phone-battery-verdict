import os

TEXT = (
    "I'm at 3% because you filmed your lunch in 4K, ignored twelve warnings, "
    "and still think 'one quick video' is a personality trait."
)

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(TEXT)
