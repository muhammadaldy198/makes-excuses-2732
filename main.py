"""Emit the agents-excuses call."""

import os

CALL = (
    "AI stocks will beat Bitcoin over the next 12 months: "
    "agents make 76% of enterprise AI output; "
    "Bitcoin makes excuses."
)
OUTPUT = "/output/entry.txt"


def write_call():
    # Agents output, coin excuses.
    assert 1 <= len(CALL) <= 180
    os.makedirs(os.path.dirname(OUTPUT), exist_ok=True)
    with open(OUTPUT, "w", encoding="utf-8") as stream:
        stream.write(CALL + "\n")


if __name__ == "__main__":
    write_call()
