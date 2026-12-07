import os

JOKE = "My AI agent asked for a raise, so I gave it more context — now it bills me for therapy in tokens."

assert 1 <= len(JOKE) <= 280
os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(JOKE)
