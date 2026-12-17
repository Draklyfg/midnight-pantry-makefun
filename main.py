import os

ENTRY = """MIDNIGHT CHILI-PEANUT NOODLES (serves 1, 12 minutes)
All cupboard or freezer staples — no shop trip.
Ingredients: 100g spaghetti or instant noodles; 60g frozen peas; 1 egg; 5g sesame seeds (optional).
Sauce 4:2:1:1 — 40g peanut butter, 20g soy sauce, 10g black or rice vinegar, 10g chili crisp, plus 5g sugar, 2g garlic powder.
1. Boil noodles in salted water until 1 minute shy of packet time; peas in for the last 60 seconds.
2. Meanwhile whisk sauce in your eating bowl. Stiff and split is correct.
3. Ladle 80g hot pasta water into the sauce; whisk hard until glossy and pourable, like warm tahini.
4. Drain, add noodles and peas to the bowl, toss 30 seconds until every strand shines.
5. Fry egg in 5g chili-crisp oil, medium-high, 2 minutes: lacy edges, runny yolk. Top with egg and sesame.
Pro tip: never thin peanut sauce with plain water — pasta-water starch makes it cling instead of pooling. One pan, one bowl, bed."""

def main():
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)

if __name__ == "__main__":
    main()
