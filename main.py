"""One Pan, One Perfect Omelette — writes the recipe to /output/entry.txt.

Pure Python stdlib, deterministic: the same bytes on every run.
"""
import os

RECIPE = """GOLDEN FRENCH OMELETTE (serves 1)

You need: 3 large eggs, 15 g butter, 1 tbsp milk, 15 g grated Gruyere, 1 tbsp chopped chives, 1/4 tsp salt, white pepper.

1. Beat the eggs with the milk, salt and pepper for 30 seconds until blended.
2. Melt the butter in a 20 cm pan over medium-low heat for 1 minute, until foaming.
3. Pour in the eggs. Stir gently for 20 seconds, then leave 30 seconds until the edges set and the top is glossy.
4. Scatter cheese and chives over one half. After 20 seconds fold the bare half over and slide onto a warm plate. Total: 2 min.

VARIATIONS
- Mushroom & thyme: saute 60 g sliced mushrooms in the butter for 2 minutes, add thyme and garlic, then pour in the eggs.
- Smoked salmon & dill: use 30 g smoked salmon and 1 tsp dill instead of the cheese.

TIPS
1. Never cook above medium-low: high heat makes an omelette rubbery.
2. Take it off the heat while the centre looks wet; residual heat finishes it.
3. Warm the plate first so it stays fluffy and golden."""

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(RECIPE)

if __name__ == "__main__":
    main()
