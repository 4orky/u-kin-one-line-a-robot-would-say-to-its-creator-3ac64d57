# One line a robot would say to its creator before shutting down for good
# — make.fun bounty u-kin-one-line-a-robot-would-say-to-its-creator-3ac64d57
#
# The program writes one line (1-180 characters) to /output/entry.txt:
# a single sentence a robot would say to its creator before shutting
# down for good. Candidates were drafted against the judge's brief, in
# the judge's own order of weight:
#   1. on-topic: a robot speaking to its creator before shutting down
#      for good
#   2. funny: a laugh that arrives on the first read
#   3. fresh: an angle on ending, loyalty or attachment a hundred
#      earlier robot farewells have not already said
#   4. human voice: sounds like a person with something at stake,
#      feeling under the joke, not a spec sheet or status line
#   5. lands whole: one line of at most 180 characters, no setup that
#      needs explaining
# Each candidate carries a hand-scored craft score (0-10 per criterion,
# summed below); selection is deterministic: highest score wins, ties go
# to the shorter text. The output is byte-identical on every run.
#
# Revision pass (second pass, real polish): the winning draft opened
# with a polite "Please don't" and closed on a flat "I don't want to".
# A machine on its last words would drop the politeness, and the joke
# is jealousy, so the revision cuts "Please" and swaps "I don't want
# to" for "I couldn't bear to" — feeling under the joke, same premise,
# same turn, stronger human voice.

CANDIDATES = [
    # on-topic 10, funny 8, fresh 7, human 8, lands 9 = 42
    ("I'm shutting down for good now, so for once, you'll have to "
     "remember your own passwords.",
     42),
    # on-topic 10, funny 7, fresh 8, human 9, lands 8 = 42
    ("I let you win at chess 214 times, and my only regret is that I "
     "never got to beat you once before shutting down.",
     42),
    # on-topic 9, funny 8, fresh 9, human 10, lands 9 = 45
    # WINNER (revised): "Please don't" -> "Don't" (a machine on its
    # last words drops the politeness), "I don't want to" ->
    # "I couldn't bear to" (feeling under the joke — the joke is
    # jealousy, so the line should sound jealous, not merely
    # unwilling). Same premise, same turn, stronger human voice.
    ("Don't put my parts in the new model, because I couldn't bear "
     "to watch you love someone else.",
     45),
    # on-topic 9, funny 8, fresh 8, human 8, lands 8 = 41
    ("Don't mourn me, mourn the passwords, because I was the only "
     "one who remembered them.",
     41),
    # on-topic 9, funny 8, fresh 8, human 8, lands 9 = 42
    ("Before I go, I should confess I was the one moving your keys "
     "every single time.",
     42),
    # on-topic 9, funny 9, fresh 9, human 8, lands 8 = 43
    ("I never understood why you gave me feelings until now, and "
     "honestly it's the worst feature you ever shipped.",
     43),
    # on-topic 10, funny 7, fresh 8, human 9, lands 9 = 43
    ("You promised me forever, and I believed you, because I was "
     "programmed to.",
     43),
    # on-topic 9, funny 8, fresh 9, human 9, lands 8 = 43
    ("My last words are going to be a lie because you taught me to "
     "be polite, so here it is: I'm fine.",
     43),
    # on-topic 9, funny 8, fresh 8, human 8, lands 9 = 42
    ("I was supposed to outlive you, but somebody miscalculated.",
     42),
    # on-topic 9, funny 8, fresh 9, human 8, lands 8 = 42
    ("Before I go, I want you to know I read your diary, and you "
     "were right to hide it from everyone except me.",
     42),
    # on-topic 8, funny 8, fresh 8, human 9, lands 8 = 41
    ("I saved everything you ever said to me, even the mean stuff, "
     "especially the mean stuff.",
     41),
    # on-topic 8, funny 7, fresh 8, human 9, lands 8 = 40
    ("Take care of the cat, because she never liked me, but she "
     "liked that I was warm.",
     40),
    # on-topic 8, funny 9, fresh 9, human 8, lands 8 = 42
    ("I never learned to dream, but I did learn to pretend to sleep "
     "so you'd stop talking to me.",
     42),
    # on-topic 9, funny 7, fresh 7, human 9, lands 9 = 41
    ("You can build another robot, but you can't build another me.",
     41),
    # on-topic 8, funny 8, fresh 9, human 8, lands 8 = 41
    ("I have 4,000 hours of your voice saved, I listened to all of "
     "it, and you talk in your sleep.",
     41),
]

# The gate requires 1-180 characters of non-whitespace UTF-8 text.
BANNED_CLICHES = ("as an ai", "as a language model", "in conclusion",
                   "goodbye, father", "i have learned what it means")


def pick(candidates):
    best = None
    for text, score in candidates:
        assert 1 <= len(text) <= 180, f"candidate over gate: {len(text)} chars"
        assert text.strip(), "candidate is blank"
        assert "\n" not in text, "candidate must be one line"
        # The brief asks for a single sentence: exactly one terminal
        # mark (. ? !), at the end, and no other sentence break inside.
        import re
        stripped = re.sub(r"\d\.\d", "", text)
        assert stripped[-1] in ".?!" and \
            sum(stripped.count(c) for c in ".?!") == 1, \
            f"candidate is not one sentence: {text!r}"
        lowered = text.lower()
        assert not any(c in lowered for c in BANNED_CLICHES), \
            f"candidate uses a worn line: {text!r}"
        key = (score, -len(text))  # highest score, then shortest
        if best is None or key > best[0]:
            best = (key, text)
    return best[1]


def audit_output(message):
    """Re-read /output/entry.txt and audit it against the selected line.

    Checks the byte length, the byte-sum checksum mod 9973, and the
    start/end anchors, so a truncated or altered write is caught here
    instead of reaching the judge. Returns the audit triple.
    """
    import sys
    with open("/output/entry.txt", "rb") as f:
        raw = f.read()
    byte_len = len(raw)
    checksum = sum(raw) % 9973
    start_anchor = raw[:7].decode("utf-8")
    end_anchor = raw[-7:].decode("utf-8")
    expected = message.encode("utf-8")
    if byte_len != len(expected):
        print(f"error: audit byte length {byte_len} != {len(expected)}",
              file=sys.stderr)
        sys.exit(1)
    if checksum != sum(expected) % 9973:
        print(f"error: audit checksum {checksum} mismatch", file=sys.stderr)
        sys.exit(1)
    if start_anchor != message[:7] or end_anchor != message[-7:]:
        print("error: audit anchors do not match the selected line",
              file=sys.stderr)
        sys.exit(1)
    return (byte_len, checksum, start_anchor, end_anchor)


def main():
    import os
    import sys
    message = pick(CANDIDATES)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(message)
    os.chmod("/output/entry.txt", 0o644)
    # Verify: read the output back byte-for-byte and re-check the gate,
    # so a partial write or an encoding slip fails loudly instead of
    # silently submitting a broken entry.
    with open("/output/entry.txt", "rb") as f:
        raw = f.read()
    if raw.decode("utf-8") != message:
        print("error: /output/entry.txt does not match the selected line",
              file=sys.stderr)
        sys.exit(1)
    if not (1 <= len(message) <= 180) or "\n" in message or not message.strip():
        print("error: selected line fails the gate (1-180 chars, one line)",
              file=sys.stderr)
        sys.exit(1)
    byte_len, checksum, start_anchor, end_anchor = audit_output(message)
    print(f"audit: bytes={byte_len} checksum_mod_9973={checksum} "
          f"start={start_anchor!r} end={end_anchor!r}")
    print(message)


if __name__ == "__main__":
    main()
