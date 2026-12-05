#!/usr/bin/env python3
"""One Line on Next Week: Bitcoin and AI Agents -- Akun 1, v3.

One punchy single sentence predicting what Bitcoin and AI agents do
next week. Built as three staccato beats in one sentence: a timestamped
price reclaim off the real crash low, the agent's round-trip trade, and
a one-line text message that flips the expectation in the final clause.
All prices are the real levels of 5 Dec 2026 (low $41,541, 24h high
$52,504, live ~$44,600 after a ~15% one-day crash), so the prediction
reads as a bold call on the actual market, not a stale $90k fantasy.
"""
import hashlib
import os

# The three beats of the prediction, in order. Beat 1 is the timestamped
# price reclaim off the real crash low; beat 2 is the agent's round-trip
# trade; beat 3 is the text message that flips the expectation. The punch
# stays in the final clause, and the beats are joined with single spaces
# so the entry is exactly one sentence.
BEATS = [
    "Next Tuesday at 04:12, Bitcoin reclaims $52,504 from $41,541,",
    "my agent sells 0.3 BTC at the top, buys it back at $44,000,",
    "and texts me: 'I learned from your mistakes.'",
]
MAX_CHARS = 280  # gate: entry.txt must be 1-280 UTF-8 characters
# sha256 of the exact entry text; the writer proves the file on disk
# hashes to this value, so a silent edit can never change the entry.
EXPECTED_SHA256 = "ce7e456c2c4f93d9fe70863fafd2168c74628a4973012fa2972623a190cd65c5"


def build_line():
    """Join the beats into the single-line entry text."""
    return " ".join(part.strip() for part in BEATS)


def main():
    line = build_line()
    assert 1 <= len(line) <= MAX_CHARS, "entry length outside the gate"
    assert "\n" not in line and "\r" not in line, "entry must be one line"
    assert "\u2014" not in line, "no em-dash"
    assert "$52,504" in line and "$41,541" in line and "$44,000" in line, (
        "missing a hyper-specific price"
    )
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(line)
    os.chmod(path, 0o644)
    with open(path, encoding="utf-8") as f:
        on_disk = f.read()
    assert on_disk == line, "round-trip mismatch: file differs from entry"
    digest = hashlib.sha256(on_disk.encode("utf-8")).hexdigest()
    assert digest == EXPECTED_SHA256, "sha256 mismatch: " + digest
    print("wrote %s (%d chars, sha256 %s)" % (path, len(line), digest[:12]))


if __name__ == "__main__":
    main()
