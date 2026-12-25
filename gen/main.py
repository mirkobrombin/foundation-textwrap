"""Prints random texts, and what the textwrap module of Python makes of them.

Each case is some lines of JSON strings: the kind, the width, the text and the
result. For `even` the result is the least sum of squares, found by trying
every way to break the text.
"""

import functools
import json
import random
import textwrap

random.seed(5)


def out(kind, width, text, result):
    for one in (kind, str(width), text, result):
        print(json.dumps(one))


def words(most, longest):
    return ["".join(random.choice("abcdefg.,") for _ in range(random.randint(1, longest)))
            for _ in range(random.randint(1, most))]


def cut(word, width):
    """A word that is too long fills lines of its own."""
    return " ".join(word[at:at + width] for at in range(0, len(word), width))


def least(parts, width):
    @functools.lru_cache(None)
    def go(at):
        best = None
        for end in range(at + 1, len(parts) + 1):
            used = len(" ".join(parts[at:end]))
            if used > width:
                break
            cost = 0 if end == len(parts) else (width - used) ** 2 + go(end)
            best = cost if best is None else min(best, cost)
        return best
    return go(0)


for _ in range(300):
    width = random.randint(1, 30)
    lines = [words(20, 12) for _ in range(random.randint(1, 3))]
    text = "\n".join("".join(w + random.choice([" ", "  ", "\t"]) for w in line) for line in lines)
    result = [textwrap.fill(" ".join(cut(w, width) for w in line), width, break_on_hyphens=False) for line in lines]
    out("fill", width, text, "\n".join(result))
    first, rest = random.choice([("- ", "  "), ("", "    "), ("    ", "")])
    parts = words(20, 9)
    out("list" if first == "- " else "hang" if first == "" else "start", 16, " ".join(parts),
        textwrap.fill(" ".join(parts), 16, initial_indent=first, subsequent_indent=rest))
    parts = words(14, 8)
    out("even", 14, " ".join(parts), str(least(parts, 14)))
    parts = words(8, 8)
    width = random.randint(6, 40)
    out("shorten", width, "  ".join(parts), textwrap.shorten(" ".join(parts), width, placeholder=" [...]"))
    text = "\n".join(random.choice(["", "  ", "    ", "\t", "  \t"]) + random.choice(["", "a b", "c  "])
                     for _ in range(random.randint(1, 5)))
    out("dedent", 0, text, textwrap.dedent(text))
    out("indent", 0, text, textwrap.indent(text, "> "))
