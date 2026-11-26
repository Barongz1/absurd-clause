"""The Absurd Clause Contest — entry for make.fun.

Writes one sentence to /output/entry.txt.
"""
import os

# The clause: deadpan legal boilerplate that quietly turns absurd — leave the app open too long and the company gets to rename your cat.
TEXT = "Clause 47.3: by accepting these terms, you agree the company may legally rename your cat if you leave the app open for more than six consecutive hours."

def write_entry():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT + "\n")

def main():
    write_entry()

if __name__ == "__main__":
    main()
