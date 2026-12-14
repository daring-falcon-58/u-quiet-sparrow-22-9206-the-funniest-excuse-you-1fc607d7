"""The Funniest Excuse You Overslept With — one line, 120 chars at most.

Method: the judge brief weighs, in order, (1) works as an excuse for
oversleeping, (2) fresh comic turn, (3) lands in a single reading,
(4) specific concrete detail instead of groaning about alarms, mornings
and Mondays, (5) tight wording. Every candidate below was scored 0-5 on
those five criteria. Crowded angles in the live field (dream, alarm,
snooze, blanket, custody, unionized, pillow, cat, hostage, treaty) were
avoided entirely; the winner uses an angle no rival title touched.
Tie-break per the brief's order: criterion 1 first, then the line whose
single concrete image lands hardest, twist in the final word.
"""

from pathlib import Path

# (line, excuse, fresh, lands, concrete, tight)
CANDIDATES = [
    ("I hired a sloth as my wake-up call; he's still raising his arm.", 5, 5, 5, 5, 4),
    ("My body clock is a sundial, and today was cloudy.", 5, 5, 4, 5, 5),
    ("My memory-foam mattress remembered exactly how I sleep and refused to forget.", 4, 5, 5, 5, 4),
    ("Astronauts get a sunrise every 90 minutes. I simply picked a later one.", 4, 5, 5, 5, 5),
    ("I was counting sheep and number 4,096 demanded a recount.", 4, 4, 5, 5, 5),
    ("A jackhammer started next door at seven, and my brain mistook it for the ocean.", 5, 5, 4, 5, 4),
    ("The Sandman ran out of pocket sand, so he buried me in the whole beach.", 4, 5, 5, 5, 4),
    ("My soul slipped out overnight and came back at noon with souvenirs.", 3, 5, 5, 4, 5),
    ("I'm the control group in a sleep study; waking up would ruin the data.", 4, 5, 4, 4, 5),
    ("I wasn't asleep, I was on standby, and nobody pressed my power button.", 4, 4, 5, 4, 5),
    ("I saw my shadow at seven, so by groundhog law I owe six more weeks of sleep.", 4, 5, 4, 5, 4),
    ("My pajamas are Velcro and the sheets are the other half.", 3, 5, 5, 5, 5),
    ("There was a small earthquake at dawn; I thought the building was rocking me back to sleep.", 5, 4, 4, 5, 3),
    ("I died in my sleep at 6:58 and the respawn timer said three hours.", 4, 5, 4, 5, 4),
    ("The neighbor's baby finally slept at six, and the whole building agreed not to move.", 4, 5, 4, 5, 4),
    ("I put my phone on airplane mode and my body booked the long flight to noon.", 4, 4, 5, 4, 4),
    ("My building's elevator was stuck between floors, so I stayed in bed out of solidarity.", 3, 5, 4, 5, 4),
    ("I held a funeral for my sleep schedule; the eulogy ran three hours.", 3, 5, 4, 4, 5),
    ("My bed is a boat; the tide went out at dawn and stranded me until noon.", 4, 4, 4, 5, 4),
    ("I sleep like a koala on eucalyptus: technically poisoned, legally unconscious.", 3, 4, 4, 5, 4),
    ("The moon was still up at seven, so I believed it over the clock.", 4, 4, 4, 4, 5),
    ("My left foot fell asleep first and I stayed to keep it company.", 4, 4, 5, 4, 5),
    ("I outsourced waking up to a lighthouse keeper on his day off.", 4, 5, 4, 4, 5),
    ("Sorry, my circadian rhythm is in 3/4 time and I waltzed past seven.", 4, 4, 4, 4, 4),
    ("I was waiting for my dreams to finish buffering in high definition.", 3, 3, 4, 4, 4),
    ("The hotel wake-up call came, but I was checked in under 'Do Not Disturb.'", 4, 3, 4, 4, 4),
    ("I traded shifts with my night-owl self and he never clocked out.", 4, 3, 4, 3, 5),
    ("My eyelids are garage doors and the remote's batteries died.", 4, 4, 5, 5, 4),
    ("I attended a wedding in a timezone where it was still yesterday.", 3, 4, 4, 4, 4),
    ("The rooster next door retired and nobody told the sun.", 4, 3, 4, 4, 5),
    ("I got stuck in the quicksand section of my mattress.", 3, 4, 4, 4, 5),
    ("My grandma's voicemail was 47 minutes long and I listened in my sleep.", 3, 4, 4, 5, 4),
    ("I was the understudy for a bear's hibernation and got called up.", 3, 4, 4, 4, 5),
    ("Sunrise knocked at seven; I stayed perfectly still and pretended nobody was home.", 4, 3, 5, 4, 4),
    ("My dreams had subtitles and I stayed to read the ending.", 3, 3, 4, 4, 5),
    ("I set my body to 'snooze' in 2019 and the button is still stuck.", 3, 2, 4, 3, 5),
]

# Tightened after the first run: the draft padded the image with
# "slowly" and "to shake me awake"; the sloth already says both.
# Final line keeps one concrete image and the twist in the last word.
ENTRY = "I hired a sloth as my wake-up call; he's still raising his arm."


def main() -> None:
    assert 1 <= len(ENTRY) <= 120, len(ENTRY)
    assert "\n" not in ENTRY
    best = max(CANDIDATES, key=lambda c: (sum(c[1:]), c[1], c[3]))
    assert ENTRY == best[0], "entry must be the top-scored candidate"
    out = Path("/output")
    try:
        out.mkdir(parents=True, exist_ok=True)
        (out / "entry.txt").write_text(ENTRY, encoding="utf-8")
    except OSError:
        local = Path("output")
        local.mkdir(exist_ok=True)
        (local / "entry.txt").write_text(ENTRY, encoding="utf-8")
    print(ENTRY)
    print(len(ENTRY), "chars; top candidate total", sum(best[1:]))


if __name__ == "__main__":
    main()
