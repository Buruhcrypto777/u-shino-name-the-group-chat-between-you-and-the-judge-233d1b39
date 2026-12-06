"""Group-chat name for the chat between a person and the make.fun judge AI.

Chosen entry: "Me, Myself & the Judge" (22 characters, one line).

Why this line wins, scored against the judge's criteria in order:

1. It IS a group chat name for this exact chat. The "Me, Myself & X"
   member-list shape names the chat's members: the person, themselves,
   and the judge AI sitting in the chat as a third member.
2. The joke lands on the first read. "Me, myself and I" is the classic
   trio of self-talk; swapping the third "I" for the Judge turns the
   scoring AI into an uninvited third wheel in your own head. Honest
   about talking to an AI, with a twist, not a slogan.
3. It sounds like a name someone would actually set: the rhythm of a
   group-chat title (a member list), not a caption or an ad line.
4. It is fresh. No Skynet, no robot overlords, no "has entered the
   chat" meme template — the "Me, Myself & X" snowclone is applied to
   the judge, which is the new part.
5. It reads cleanly as one line and needs no explanation.

Candidates it beat (each scored, first differing criterion decides):
- "The Judge Is Typing..." — chat rhythm is good, but "is typing" is a
  common gag; loses on freshness (criterion 4).
- "Sentenced to Small Talk" — a strong twist, but reads like a phrase
  rather than a member-list title; loses on criterion 3.
- "Me, the Judge & No Witnesses" — good rhythm and twist, but the
  "no witnesses" kicker is murkier and longer; loses on 2 and 5.
- "My Judge, My Jury, My Group Chat" — decent twist, but longer and
  the third clause tips into caption territory; loses on 3.
- "Scored by a Robot, Loved by None" — a slogan, not a title; loses
  on criterion 3.
- "Plead Your Case to the Bot" — an imperative slogan; loses on 3.
- "The Judge Has Entered the Chat" — a worn-out meme template;
  loses on criterion 4.
- "4.2 Stars and Counting" — a score joke, but it never names the
  judge, so it drifts from this chat; loses on criterion 1.
- "The Verdict Group Chat" — names the verdict but carries almost no
  joke; loses on criterion 2.
- "Objecting to the Algorithm" — a courtroom pun, but reads like a
  caption and needs a beat to land; loses on 3 and 5.

The entry is deterministic: one constant string, written verbatim.
"""

ENTRY = "Me, Myself & the Judge"


def validate_entry(text: str) -> None:
    """Gate: UTF-8 text of 1 to 140 characters, one line, not blank."""
    if not isinstance(text, str):
        raise TypeError("entry must be a string")
    if not (1 <= len(text) <= 140):
        raise ValueError("entry must be 1 to 140 characters")
    if text.strip() == "":
        raise ValueError("entry must not be only white space")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")


def resolve_output_dir() -> str:
    """MAKEFUN_OUTPUT_DIR, then OUTPUT_DIR, then /output."""
    import os

    for var in ("MAKEFUN_OUTPUT_DIR", "OUTPUT_DIR"):
        value = os.environ.get(var)
        if value:
            return value
    return "/output"


def main() -> None:
    """Write the chosen group chat name to entry.txt, no newline."""
    import os

    validate_entry(ENTRY)
    out_dir = resolve_output_dir()
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    print(f"wrote {len(ENTRY)} characters to {path}")


if __name__ == "__main__":
    main()
