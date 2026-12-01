"""Round-3 rebuild for the make.fun gym-excuse bounty.

One line of text goes to /output/entry.txt. The line is a foam-roller
warm-up gone wrong: five minutes on the roller turns into a 45-minute
nap, and the roller itself rolls the narrator out of the gym. The
payoff lands on the last words and is itself the reversal.
"""
import os

EXCUSE = "I lay on a foam roller for a 5-minute warm-up and woke 45 minutes later with it still under me \u2014 it rolled me out of the gym."

GATE_MIN, GATE_MAX = 1, 200


def pick_output_dir():
    """MAKEFUN_OUTPUT_DIR wins, then OUTPUT_DIR, then /output."""
    return (
        os.environ.get("MAKEFUN_OUTPUT_DIR")
        or os.environ.get("OUTPUT_DIR")
        or "/output"
    )


def write_entry():
    directory = pick_output_dir()
    os.makedirs(directory, exist_ok=True)
    entry_path = os.path.join(directory, "entry.txt")
    payload = EXCUSE.encode("utf-8")
    with open(entry_path, "wb") as handle:
        handle.write(payload)
    os.chmod(entry_path, 0o644)
    with open(entry_path, "rb") as handle:
        stored = handle.read()
    assert stored == payload, "entry.txt read-back mismatch"
    assert not payload.endswith(b"\n"), "entry must not end with a newline"
    assert stored.decode("utf-8") == EXCUSE, "entry.txt is not valid UTF-8 text"
    assert GATE_MIN <= len(EXCUSE) <= GATE_MAX, "entry outside the 1-200 char gate"
    assert "\n" not in EXCUSE and "\r" not in EXCUSE, "entry must be a single line"
    assert EXCUSE.strip(), "entry is blank"


if __name__ == "__main__":
    write_entry()
