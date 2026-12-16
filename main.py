import os

ENTRY = 'Brown Butter Banana Toast\nIngredients: 1 ripe banana, 1 thick slice sourdough, 1 tbsp salted butter.\n1. Melt butter in a pan over medium heat until foaming and nutty, about 2 minutes.\n2. Toast bread in the butter 1 minute per side until crisp and golden.\n3. Mash banana with a fork, spread thickly, and warm in the pan 30 seconds.\nCrisp, salty, caramel-sweet — like banana bread that took three minutes.'

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")

if __name__ == "__main__":
    main()
