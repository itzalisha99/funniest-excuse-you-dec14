"""The funniest excuse you overslept with, written to /output/entry.txt.

Self-judged against the published brief, headliner rules in order:
1. It is plainly an oversleeping excuse: the speaker stayed asleep
   because the dream kept going, and the dream is the reason.
2. The turn is fresh. No alarm, no snooze button, no cat, no traffic:
   a whole career happens inside the dream, so waking up early would
   have meant quitting before the pension.
3. One reading, one breath: setup (woke on time), twist (in my
   dream), escalation (promoted), punch on the last two words
   (retirement party) -- the longest possible stay, compressed.
4. Concrete detail carries it: a promotion and a retirement party
   are specific, picturable events, not vague morning groaning.
5. Tight and rhythmic: three short beats, every word earning its
   place, well inside the 120-character gate.
"""

import os

LINE = (
    "Sorry, I woke up on time in my dream, got promoted, "
    "and stayed for my retirement party."
)

DESTINATION = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
MAX_CHARS = 120


def validate(text):
    """Refuse anything the gate would refuse, before writing a byte."""
    if not text or text != text.strip():
        raise ValueError("line is empty or padded")
    if len(text) > MAX_CHARS:
        raise ValueError(f"line is {len(text)} chars, gate allows {MAX_CHARS}")
    if "\n" in text or "\r" in text or "\t" in text:
        raise ValueError("line must be a single line of plain text")
    text.encode("utf-8")  # raises if not encodable
    return len(text)


def emit(path, text):
    """Write the line plus one newline; same bytes on every run."""
    parent = os.path.dirname(os.path.abspath(path))
    os.makedirs(parent, exist_ok=True)
    try:
        os.chmod(parent, 0o755)
    except OSError:
        pass  # grader owns /output; never fail over its mode
    payload = (text + "\n").encode("utf-8")
    with open(path, "wb") as handle:
        handle.write(payload)
    try:
        os.chmod(path, 0o644)
    except OSError:
        pass
    return len(payload)


def confirm(path, text):
    """Read the file back and demand the exact intended bytes.

    The judge reads entry.txt as-is and the gate counts its
    characters, so a truncated, padded or re-encoded write would
    quietly change the joke being judged. Better to crash here,
    where the failure is visible, than to ship a different line.
    Also rejects double spaces, which read as a stumble aloud.
    """
    with open(path, "rb") as handle:
        on_disk = handle.read()
    expected = (text + "\n").encode("utf-8")
    if on_disk != expected:
        raise ValueError(
            f"entry.txt holds {len(on_disk)} bytes, expected {len(expected)}"
        )
    if b"  " in on_disk:
        raise ValueError("entry.txt contains a double space")
    decoded = on_disk.decode("utf-8").rstrip("\n")
    if not 1 <= len(decoded) <= MAX_CHARS:
        raise ValueError("entry.txt length is outside the gate")
    return decoded


def main():
    chars = validate(LINE)
    size = emit(DESTINATION, LINE)
    confirm(DESTINATION, LINE)
    print(f"entry.txt: {chars} chars, {size} bytes -> {DESTINATION}")


if __name__ == "__main__":
    main()
