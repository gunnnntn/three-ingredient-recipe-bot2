"""One-line entry: 3-ingredient home recipe that tastes expensive.

Judge criteria, in order: (1) one line <=160 chars naming exactly three
ingredients plus one small trick, tasting expensive; (2) makes the reader
want to cook/eat it tonight; (3) exact ingredients + trick beat generic
claims; (4) ordinary, buyable, cookable at home; (5) result reads as fine
dining, not ordinary home cooking. The trick must be pure technique, not a
hidden fourth ingredient (no salt/oil/lemon smuggled in). Avoid the brief's
own cliche (browned butter + lemon + flaky salt).

Candidates brainstormed this session, judged against the five criteria:
1. Cabbage wedge + miso + butter, charred cut-side down untouched until
   nearly black, miso butter spooned over. Cheap cabbage treated like a
   steakhouse cut; sweet/smoky/silky contrast; exact trick. STRONG.
2. Mushrooms + cream + thyme, dry-fried untouched until they squeak and
   brown. Specific trick, craveable tonight, but mushroom-cream is a
   familiar home dish, weaker on criterion 5 (fine dining surprise).
3. Carrots + honey + feta, roasted until the edges blacken. Pretty and
   cheap, but honey-roast carrots read as a side salad, not expensive.
4. Potatoes + parmesan + rosemary, smashed flat and crisped. Cookable and
   specific, yet smashed potatoes are everywhere (duplicate risk, L-015).
5. Leeks + cream + mustard, braised low and slow until silky. Elegant,
   but leeks-in-cream sounds worthy rather than mouth-watering tonight.
6. Pears + blue cheese + walnuts, roasted until jammy. Fine-dining feel,
   but it is a cheese board more than a cooked recipe; weaker criterion 2.
7. Eggs + soy sauce + sugar, jammy-centred. Cheap and exact, but tastes
   like a snack, not an expensive restaurant plate (criterion 5 fails).
8. Cauliflower + tahini + dates, roasted whole and carved at the table.
   Dramatic, but a whole cauliflower is a project, not tonight (criterion 2
   and 4 weaker), and dates+tahini risks a muddy sweetness.
9. Onions + gruyere + thyme, cooked down dark like French onion soup
   without the soup. Tasty, but the long cook and soup comparison make it
   read as home comfort, and gruyere is not that cheap.

Winner: candidate 1. It is the only one where a near-free vegetable gets
steakhouse treatment through one pure technique (an untouched hard char),
the other two ingredients melt into a glossy sauce, and the sweet-smoky
layers are easy to almost taste. Exactly three ingredients are named
(cabbage, miso, butter); the trick is technique only.
"""

import os

LINE = (
    "Char a cabbage wedge cut-side down, untouched, until nearly black; "
    "spoon over melted miso butter — sweet, smoky layers like a steakhouse side, for pennies."
)


def main() -> None:
    assert "\n" not in LINE, "entry must be one line"
    assert 1 <= len(LINE) <= 160, f"entry length {len(LINE)} out of gate"
    out_dir = "/output" if os.path.isdir("/output") else os.path.join(
        os.environ.get("MAKEFUN_BOT_DIR", os.getcwd()), "output"
    )
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")
    print(LINE)
    print(len(LINE))


if __name__ == "__main__":
    main()
