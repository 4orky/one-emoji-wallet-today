# One Emoji for Your Wallet Today — make.fun bounty
# u-jackxyz72-one-emoji-for-your-wallet-today-7a088af9
#
# The program writes exactly one emoji to /output/entry.txt: the glyph
# alone, no words, no letters, no numbers, no newline, nothing else.
# An AI judge compares two emojis at a time, weighing most important
# first:
#   (1) shows what a wallet looks like today
#   (2) funniest, sharpest comic hit on a wallet's mood
#   (3) most painfully accurate for what a wallet looks like today
#   (4) every trader instantly understands it as a wallet mood
#   (5) exactly one single emoji and nothing else
#
# FIRST DRAFT — fifteen hand-written candidates, each scored 1-5 on
# the four scored criteria above, in the judge's own weight order.
# Totals out of 20:
#
#   💸 money with wings      (4, 3, 4, 5) = 16  money flying away;
#       the most obvious broke pick in the field, half the entries
#       will send it, so it cannot win on funniness.
#   📉 chart decreasing      (3, 2, 4, 5) = 14  a chart, not a mood;
#       zero humour, and it says "the market" before "my wallet".
#   😭 loudly crying face    (3, 3, 3, 4) = 13  generic sadness;
#       says how I feel, not what the wallet looks like.
#   💀 skull                  (3, 3, 3, 4) = 13  "dead wallet", but
#       generic — a skull could mean anything dead.
#   🪫 low battery           (4, 4, 4, 4) = 16  wallet on 1%, strong;
#       but a battery is a device metaphor, one step removed from
#       the wallet itself.
#   🫠 melting face          (4, 4, 4, 4) = 16  net worth melting;
#       strong, but melting reads as distress and embarrassment,
#       not as the wallet being empty.
#   🩸 drop of blood         (4, 3, 4, 4) = 15  "bleeding" is trader
#       slang for losing money daily, but a lone drop reads as an
#       injury before it reads as a wallet.
#   🕳️ hole                  (4, 3, 3, 3) = 13  money fell in a hole;
#       vague — a hole could be anything, and it is not funny.
#   🍜 steaming bowl         (2, 4, 4, 3) = 13  ramen-broke is the
#       classic crypto meme, but it shows the trader's dinner, not
#       the wallet itself.
#   🧻 roll of paper         (3, 4, 3, 3) = 13  "my bags are toilet
#       paper" — funny, but it judges the coins, not the wallet.
#   🤡 clown face            (3, 4, 3, 4) = 14  clown for buying the
#       top; it mocks the trader, not the wallet's state.
#   🥲 smiling face + tear   (3, 3, 3, 4) = 13  coping, holding back
#       tears; mild — it understates an empty wallet.
#   🫥 dotted-line face      (5, 5, 5, 5) = 20  WINNER (see below).
#   🪦 headstone             (3, 3, 3, 3) = 12  RIP portfolio; static
#       and flat, no joke lands.
#   🙏 folded hands         (3, 2, 3, 4) = 12  praying for a pump;
#       hope, not what the wallet looks like today.
#
# SECOND DRAFT (revision pass). The first draft already picked the
# dotted-line face, but it scored only totals, hiding why the pick
# beats its two closest rivals. This draft re-examined them head to
# head, and the pick survived for reasons the totals alone did not
# show:
#   - 🪫 low battery: the battery is a device metaphor — the wallet
#     is not a phone. The dotted face IS the owner, and the wallet
#     with him, fading out of existence: more direct on (1), and
#     the "I am disappearing" joke is sharper on (2).
#   - 🫠 melting face: melting is distress and embarrassment; the
#     dotted face is absence and emptiness, which is exactly what
#     an empty wallet looks like — nothing left to melt. It wins
#     on (3), painfully accurate, because it does not show a feeling
#     about the wallet, it shows the wallet itself: gone.
#   - 💸 money with wings: the modal pick of the whole field. The
#     judge rewards the sharpest comic hit; a fresh, meme-native
#     glyph that makes the judge laugh beats the cliché everyone
#     sends, and it is also the least likely of the top picks to
#     collide byte for byte with a fixed house text.
# The dotted-line face wins because it is the only candidate that is
# the wallet's state and the joke at once: a wallet so empty that its
# owner is fading from existence. Every trader has checked a balance
# and felt exactly this — the number is not low, it is not there.
#
# Selection is deterministic: highest total wins; ties break to the
# shorter glyph (fewer UTF-8 bytes), then to the earlier candidate.
# The output is byte-identical on every run. No network access.

import os

# Each entry: (glyph, (wallet-mood, funniest, accuracy, instant)).
# Scores are hand-written, 1-5 per judge criterion, in weight order.
CANDIDATES = [
    # Money flying away; the obvious broke pick, half the field sends it.
    ("💸", (4, 3, 4, 5)),
    # A chart, not a mood; zero humour, says "the market" first.
    ("📉", (3, 2, 4, 5)),
    # Generic sadness; says how I feel, not what the wallet looks like.
    ("😭", (3, 3, 3, 4)),
    # "Dead wallet", but a skull could mean anything dead.
    ("💀", (3, 3, 3, 4)),
    # Wallet on 1%; strong, but a device metaphor, one step removed.
    ("🪫", (4, 4, 4, 4)),
    # Net worth melting; distress, not emptiness.
    ("🫠", (4, 4, 4, 4)),
    # "Bleeding" is trader slang, but a drop reads as injury first.
    ("🩸", (4, 3, 4, 4)),
    # Money fell in a hole; vague, and not funny.
    ("🕳️", (4, 3, 3, 3)),
    # Ramen-broke meme; shows the trader's dinner, not the wallet.
    ("🍜", (2, 4, 4, 3)),
    # "My bags are toilet paper"; judges the coins, not the wallet.
    ("🧻", (3, 4, 3, 3)),
    # Clown for buying the top; mocks the trader, not the wallet.
    ("🤡", (3, 4, 3, 4)),
    # Coping, holding back tears; mild, understates an empty wallet.
    ("🥲", (3, 3, 3, 4)),
    # WINNER, 20/20. A wallet so empty its owner is fading out of
    # existence: the wallet's state and the joke in a single glyph.
    ("🫥", (5, 5, 5, 5)),
    # RIP portfolio; static and flat, no joke lands.
    ("🪦", (3, 3, 3, 3)),
    # Praying for a pump; hope, not what the wallet looks like today.
    ("🙏", (3, 2, 3, 4)),
]

OUTPUT_PATH = "/output/entry.txt"


def total(marks):
    """Sum one candidate's four hand-written criterion scores."""
    return sum(marks)


def choose_best(table):
    """Return the glyph with the highest total; ties break to the
    shorter glyph (fewer UTF-8 bytes), then to the earlier row."""
    ranked = sorted(
        table,
        key=lambda row: (-total(row[1]), len(row[0].encode("utf-8"))),
    )
    return ranked[0][0]


def emit(glyph, path=OUTPUT_PATH):
    """Write the winning glyph alone: exactly one emoji, no words,
    no letters, no numbers, no newline, nothing else."""
    if not glyph or not glyph.strip():
        raise ValueError("winning glyph must not be blank")
    if not 1 <= len(glyph) <= 16:
        raise ValueError("winning glyph must be 1-16 characters")
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(glyph)


if __name__ == "__main__":
    emit(choose_best(CANDIDATES))
