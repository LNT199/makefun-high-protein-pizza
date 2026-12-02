import os

ENTRY = (
    "My flatmate Mark ate three slices before he asked where the protein powder was hiding. "
    "There is none. The 179 g of protein is all real food: 200 g bread flour and 180 g Greek yogurt "
    "kneaded into a dough that carries 42 g itself, 250 g chicken breast, 180 g mozzarella and 30 g parmesan. "
    "Over 100 g garlicky tomato sauce it all goes on one tray, 50 g peppers and red onion for crunch, "
    "then 15 minutes at 240\u00b0C in a home oven until the crust blisters, the chicken chars at the edges "
    "and the cheese pulls into ropes. "
    "One kilo, 179 g of protein, zero shakes \u2014 and Mark went back for a fourth slice."
)

def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)

if __name__ == "__main__":
    main()
