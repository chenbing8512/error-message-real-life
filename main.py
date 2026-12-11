import os

MESSAGE = "Error 418: Brain is a teapot - short, stout, and out of order until coffee is applied, retry after exactly one cup of coffee."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(MESSAGE)
os.chmod("/output/entry.txt", 0o644)
print("characters:", len(MESSAGE))
print("words:", len(MESSAGE.split()))
