# One emoji for your wallet today — make.fun bounty entry
# Contest: u-jackxyz72-one-emoji-for-your-wallet-today-7a088af9
# ~
# The job: print exactly one emoji to /output/entry.txt, and nothing
# else around it. An AI judge pits two emojis against each other and
# scores them on four things, in this order of importance:
#   1. how well it shows what a wallet looks like today
#   2. how funny / sharp the comic hit is
#   3. how painfully accurate it is for a wallet right now
#   4. how instantly any trader reads it as a wallet mood
# A fifth rule sits above all of them: exactly one emoji, nothing else.
# ~
# FIRST PASS — fifteen emojis I wrote out by hand, each graded 1-5 on
# the four criteria above, in the judge's weight order. Totals /20:
# ~
#   💸 money with wings      (4, 3, 4, 5) = 16 — cash flying off;
#       the first pick everyone thinks of, so it cannot be the
#       funniest one in the room.
#   🕳️ hole                  (4, 3, 3, 4) = 14 — money fell in;
#       reads as a hole in the ground before it reads as a wallet.
#   🪫 low battery           (4, 4, 4, 4) = 16 — wallet on 1%;
#       good, but a battery belongs to a phone, not to a wallet.
#   🫠 melting face          (4, 4, 4, 4) = 16 — net worth melting
#       away; strong, but melting is embarrassment, not emptiness.
#   😭 loudly crying face    (3, 3, 3, 4) = 13 — pure sadness;
#       it shows my face, not the state of the wallet.
#   🪦 headstone             (3, 3, 3, 3) = 12 — RIP portfolio;
#       flat, no joke actually lands.
#   🧾 receipt                (3, 3, 4, 3) = 13 — a receipt for
#       nothing bought; clever, but a receipt is paperwork, and
#       most traders will not get it in half a second.
#   🫥 dotted-line face      (5, 5, 5, 5) = 20 — WINNER, see below.
#   💀 skull                  (3, 3, 3, 4) = 13 — "dead wallet";
#       a skull can mean anything dead, it is not specific.
#   🍜 steaming bowl         (2, 4, 4, 3) = 13 — ramen-broke, the
#       classic crypto joke; but it shows dinner, not the wallet.
#   🧻 roll of paper         (3, 4, 3, 3) = 13 — "my bags are
#       toilet paper"; it insults the coins, not the wallet.
#   🤡 clown face            (3, 4, 3, 4) = 14 — bought the top;
#       it mocks the trader, not what the wallet looks like.
#   🩸 drop of blood         (4, 3, 4, 4) = 15 — "bleeding" is
#       trader slang for losing daily, but a lone drop reads as
#       an injury before it reads as a wallet.
#   📉 chart decreasing      (3, 2, 4, 5) = 14 — a falling chart;
#       it is the market, not a mood, and it is not funny.
#   🙏 folded hands         (3, 2, 3, 4) = 12 — praying for a
#       pump; hope is the opposite of what the wallet looks like.
# ~
# SECOND PASS (revision). The first pass already had the dotted-line
# face on top, but the totals hid the real reason it beats the two
# 16-point rivals, so I re-judged the top three head to head:
#   - Against 🪫: a battery is a gadget metaphor — the wallet is
#     not a phone. The dotted face IS the holder, and the wallet
#     with him, blinking out: it shows the state itself (criterion
#     1) instead of borrowing a metaphor for it.
#   - Against 🫠: melting is a feeling about the loss — distress,
#     embarrassment. The dotted face is the loss itself: absence.
#     An empty wallet has nothing left to melt, so on criterion 3,
#     painful accuracy, absence beats distress.
#   - Against 💸: money with wings is the field's default answer.
#     The judge rewards the sharpest comic hit, and a fresh,
#     meme-native glyph that makes it laugh beats the cliché that
#     half the entries send.
# The dotted-line face is the only candidate where the wallet's
# state and the joke are the same thing: a wallet so empty its
# owner is fading from existence. Anyone who has opened a wallet
# to find the number is not low but simply not there knows it.
# ~
# Picking is deterministic: best total wins; a tie goes to the
# glyph with fewer UTF-8 bytes, then to the earlier row. The same
# input always gives the same single glyph. No network access.

from pathlib import Path
from unicodedata import category

# (glyph, nickname, (state, funny, accuracy, instant)) — marks are
# hand-written, 1-5 per judge criterion, in the judge's weight order.
FIELD = [
    ("💸", "money with wings", (4, 3, 4, 5)),
    ("🕳️", "hole", (4, 3, 3, 4)),
    ("🪫", "low battery", (4, 4, 4, 4)),
    ("🫠", "melting face", (4, 4, 4, 4)),
    ("😭", "loudly crying face", (3, 3, 3, 4)),
    ("🪦", "headstone", (3, 3, 3, 3)),
    ("🧾", "receipt", (3, 3, 4, 3)),
    # TOP PICK, 20/20: a wallet so empty that its owner is fading
    # out of existence — the wallet's state and the joke, one glyph.
    ("🫥", "dotted-line face", (5, 5, 5, 5)),
    ("💀", "skull", (3, 3, 3, 4)),
    ("🍜", "steaming bowl", (2, 4, 4, 3)),
    ("🧻", "roll of paper", (3, 4, 3, 3)),
    ("🤡", "clown face", (3, 4, 3, 4)),
    ("🩸", "drop of blood", (4, 3, 4, 4)),
    ("📉", "chart decreasing", (3, 2, 4, 5)),
    ("🙏", "folded hands", (3, 2, 3, 4))]

DEST = Path("/output/entry.txt")


def tally(scores):
    """Add up one candidate's four hand-written criterion marks."""
    return sum(scores)


def elect(rows):
    """Return the winning glyph: best total first, then the shorter
    glyph in UTF-8 bytes, then the earlier row on a full tie. The
    row index is part of the sort key, so the tie-break does not
    lean on sort stability to stay deterministic."""
    ordered = sorted(enumerate(rows), key=lambda pair: (
        -tally(pair[1][2]),
        len(pair[1][0].encode("utf-8")),
        pair[0]))
    return ordered[0][1][0]


def guard_single_emoji(glyph):
    """Refuse anything that is not exactly one emoji before a byte
    is written: one code point, an emoji symbol (Unicode category
    So), printable, no whitespace anywhere, and four UTF-8 bytes at
    most, so a bad pick can never reach the output file."""
    if len(glyph) != 1:
        raise ValueError("winner must be exactly one emoji character")
    if glyph != glyph.strip() or glyph.isspace():
        raise ValueError("winner must carry no whitespace")
    if category(glyph) != "So":
        raise ValueError("winner must be an emoji symbol (category So)")
    if not glyph.isprintable():
        raise ValueError("winner must be a printable character")
    if len(glyph.encode("utf-8")) > 4:
        raise ValueError("winner must be a single emoji code point")


def publish(glyph, dest=DEST):
    """Write the winning glyph alone: one emoji, no words, no
    letters, no numbers, no trailing newline, nothing else. The
    file is read back after writing and the bytes compared, so a
    partial or altered write is caught here instead of at grading."""
    guard_single_emoji(glyph)
    dest.parent.mkdir(parents=True, exist_ok=True)
    dest.write_text(glyph, encoding="utf-8")
    if dest.read_bytes() != glyph.encode("utf-8"):
        raise ValueError("output file does not match the winning glyph")


if __name__ == "__main__":
    publish(elect(FIELD))
