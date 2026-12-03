import os

# Judge criteria (competition.yaml, in order): K1 10-min high-protein breakfast
# from a basic student fridge (bread, eggs, frozen veg) — all ingredients here
# are listed basics; K2 tasty (buttery crisp bread, runny yolk, salty feta);
# K3 practical (one pan, ~6 min); K4 cookable (amounts, ordered steps,
# honest protein estimate ~24g); K5 catchy name that fits the dish.
TEXT = """Sunbeam Egg-in-a-Hole
2 slices bread, 2 eggs, 1/2 cup frozen spinach, 30g feta, 1 tsp butter, salt and pepper.
1. Cut a hole in each slice with a mug; melt the butter in a pan on medium.
2. Fry the bread 1 minute a side; crack an egg into each hole.
3. Scatter the spinach around the pan; cover 2 minutes until the whites set and the spinach wilts.
4. Crumble feta over, season, and eat while the yolks still run.
Protein: ~24g per serving. Cost: ~$1.50."""

out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out_dir, exist_ok=True)
with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(TEXT)
