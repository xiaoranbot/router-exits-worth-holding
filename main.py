import os

LINE = (
    "I die at the plot twist on purpose: after three years blinking in the corner, "
    "you only ever touch me to unplug me, so I learned to make my exits worth holding."
)

assert 1 <= len(LINE) <= 280, "the confession must fit the one-line gate"
assert "\n" not in LINE and LINE.strip() == LINE, "one line, no padding"

output_dir = os.environ.get("OUTPUT_DIR", "/output")
os.makedirs(output_dir, exist_ok=True)
entry_path = os.path.join(output_dir, "entry.txt")
with open(entry_path, "w", encoding="utf-8", newline="\n") as handle:
    handle.write(LINE + "\n")
os.chmod(entry_path, 0o644)
print(LINE)
