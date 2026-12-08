import os

# Chosen over the "optimized for what I could verify" draft: concrete
# examples (user_id, total) land faster and the punch closes the line.
LINE = (
    "They're all data2 because user_id implied we knew the user and "
    "total implied we could add; I won't let variable names make "
    "promises the code can't keep."
)

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
