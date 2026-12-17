"""Cat's Out-of-Office — entry for make.fun.

One auto-reply, at most 200 characters. Clause one is the brief:
out of office, urgent mail delegated. The deputy is the true,
legible detail no neighbour can copy — Mili, the 4.5 kg Teddy —
and the second time, 9:00, is when every word gets sat on.
No calico, wink, clover, collar or shop detail.
"""
import os


def get_line():
    deputy = "Mili, the 4.5 kg Teddy"
    return (
        f"Out of office until Monday: urgent mail goes to {deputy}; "
        "by 9:00 he will have sat on every word you sent."
    )


def main():
    line = get_line()
    assert 1 <= len(line) <= 200, len(line)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(line)


if __name__ == "__main__":
    main()
