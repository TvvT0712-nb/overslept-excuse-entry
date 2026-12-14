"""Write one oversleeping excuse to /output/entry.txt.

Candidates were scored against the published judge brief, in its order:
(1) works as an excuse for oversleeping, (2) fresh comic turn,
(3) lands in a single reading, (4) specific concrete detail,
(5) tight, rhythmic wording. Crowded mechanisms in this field
(dream / alarm / snooze / blanket / cat / pillow / union / custody)
were deliberately avoided; every line below is original to this entry.
"""
import os

# (line, excuse, fresh, lands, specific, tight) -- each score 0..10,
# judged blind against the brief before any line was picked.
CANDIDATES = [
    ("A mosquito spent the night swirling my blood like a sommelier; by dawn I was the empty bottle.", 8, 10, 9, 10, 9),
    ("A mosquito kept me up all night, swirling my blood like a sommelier; by dawn I was the empty bottle.", 9, 10, 9, 10, 9),
    ("At 3 a.m. a mosquito opened a tasting room on my arm; by dawn I was the empty bottle.", 8, 10, 9, 10, 10),
    ("One mosquito ran a tasting on my blood all night; by dawn I was the empty bottle.", 8, 9, 9, 9, 10),
    ("My left eye opened at seven, saw the right still asleep, and went back to check on it.", 10, 9, 9, 8, 10),
    ("My memory-foam mattress remembered every reason not to get up and played them back at seven.", 9, 8, 8, 8, 8),
    ("At seven I sat up, my spine filed a formal objection, and we reconvened horizontally.", 9, 8, 9, 7, 9),
    ("My body woke at seven, saw the cold floor, and voted to remain a rumor until nine.", 10, 8, 8, 7, 9),
    ("I woke at seven, but my legs had called in sick and left me as their emergency contact.", 9, 8, 9, 7, 9),
    ("The birds started chirping in surround sound, so I stayed in bed for the album I never bought.", 8, 8, 8, 8, 8),
    ("My Roomba got stuck under the bed at 6:58, whispered for help, and the rescue team fell asleep.", 9, 9, 8, 10, 8),
    ("The neighbor's toddler learned my name through the wall at 3 a.m.; by sunrise I was adopted and exhausted.", 8, 9, 8, 9, 7),
    ("My bed offered dental, weekends off, and one warm hour as a signing bonus; I accepted.", 8, 8, 9, 8, 9),
    ("I tried to rise at seven, but gravity had updated its terms and my mattress accepted for me.", 9, 7, 8, 7, 8),
    ("I counted sheep until one filed a workers' comp claim, and the paperwork kept me up till dawn.", 8, 8, 8, 8, 8),
    ("Sorry, I couldn't leave mid-heist; I was the getaway driver and the crew was counting on me.", 6, 9, 9, 8, 9),
    ("I woke at seven, but my shadow was still in bed, and I refuse to go anywhere without it.", 9, 9, 9, 7, 9),
    ("At seven my reflection in the black phone screen looked so disappointed I went back to apologize.", 8, 8, 8, 9, 8),
    ("The cold floor and I had a staring contest at seven; it won, and I stayed horizontal.", 9, 8, 9, 7, 9),
    ("Sorry, my body converted 7 a.m. into a suggestion and the bed seconded the motion.", 9, 7, 9, 6, 9),
]

# Brief order as weights: excuse first, then freshness, landing,
# specificity, tightness. Shorter lines win exact ties (the contest
# tie-break also prefers fewer bytes).
WEIGHTS = (5, 4, 3, 2, 1)


def score(candidate):
    line, *marks = candidate
    return sum(w * m for w, m in zip(WEIGHTS, marks))


def pick():
    for line, *_ in CANDIDATES:
        assert line.strip() == line and "\n" not in line
        assert 1 <= len(line) <= 120, line
    return min(CANDIDATES, key=lambda c: (-score(c), len(c[0].encode())))[0]


def main():
    line = pick()
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(line + "\n")
    print(line)


if __name__ == "__main__":
    main()
