#!/usr/bin/env python3
"""Entry for make.fun bounty: One Perfect Dish: The Indonesian Recipe Bounty"""
import os

TEXT = "NASI GORENG KAMPUNG — Indonesia's favourite fried rice (serves 2, 20 minutes)\n\nINGREDIENTS:\n- 2 cups cold cooked jasmine rice (day-old is best)\n- 2 eggs\n- 2 cloves garlic, minced; 1 small shallot, sliced; 1 red chilli, sliced\n- 1 chicken breast or 100g prawns, diced\n- 2 tbsp kecap manis (sweet soy sauce); 1 tbsp soy sauce; 1 tsp shrimp paste (optional)\n- 2 tbsp cooking oil; salt and pepper\n- To serve: cucumber slices, tomato wedges, crispy shallots, prawn crackers\n\nSTEPS:\n1. Heat the oil in a wok on high; fry the egg, break it into ribbons, and set aside.\n2. Fry garlic, shallot and chilli for 30 seconds until fragrant, then add the chicken or prawns and cook through.\n3. Add the cold rice, breaking up every clump; stir-fry 3 minutes until the grains dance in the wok.\n4. Stir in kecap manis, soy sauce and shrimp paste; fry 2 more minutes until every grain is glossy brown.\n5. Fold the egg ribbons back in, season with salt and pepper, and serve hot with cucumber, tomato, crispy shallots and prawn crackers."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        os.makedirs(out_dir, exist_ok=True)
    except OSError:
        out_dir = "."
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(TEXT)
    try:
        os.chmod(path, 0o644)
    except OSError:
        pass
    print(TEXT)


if __name__ == "__main__":
    main()
