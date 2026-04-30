from pathlib import Path
from PIL import Image
import json
import random

EDITION_SIZE = 100
CANVAS_SIZE = (1600, 1600)

COLLECTION_NAME = "Lucky Cat NFT"
DESCRIPTION = "A clean vector-style lucky cat NFT collection."

# After uploading images to IPFS, set this to:
# ipfs://IMAGE_CID/
IMAGE_BASE_URI = "ipfs://CHANGE_ME_IMAGES/"

# Output directory should match the main generator
OUTPUT_DIR = Path("../output")

TRAIT_ORDER = [
    "background",
    "fur",
    "pattern",
    "effect",
    "eyes",
    "collar",
    "hat",
    "prop",
]

TRAITS_DIR = Path("traits")
OUTPUT_DIR = Path("output")
IMAGE_DIR = OUTPUT_DIR / "images"
METADATA_DIR = OUTPUT_DIR / "metadata"

RARITY_WEIGHTS = {
    "background": {"blue": 40, "orange": 30, "pink": 20, "gold": 10},
    "fur": {"white": 40, "orange": 25, "black": 15, "gray": 15, "gold": 5},
    "pattern": {"none": 45, "spots": 25, "stripes": 20, "calico": 8, "split": 2},
    "effect": {"none": 75, "glow": 15, "glitch": 7, "galaxy": 3},
    "eyes": {"normal": 45, "sleepy": 25, "angry": 15, "laser": 10, "gold": 5},
    "collar": {"red_bell": 45, "black": 25, "gold_chain": 20, "spiked": 10},
    "hat": {"none": 40, "beanie": 25, "cap": 20, "crown": 10, "halo": 5},
    "prop": {"none": 35, "coin": 30, "cash": 20, "katana": 10, "fireball": 5},
}

FORBIDDEN_COMBOS = [
    {"hat": "crown", "effect": "halo"},
    {"fur": "gold", "effect": "galaxy"},
]

def weighted_choice(trait_type):
    names = list(RARITY_WEIGHTS[trait_type].keys())
    weights = list(RARITY_WEIGHTS[trait_type].values())
    return random.choices(names, weights=weights, k=1)[0]

def pick_traits():
    while True:
        traits = {trait_type: weighted_choice(trait_type) for trait_type in TRAIT_ORDER}
        if not is_forbidden(traits):
            return traits

def is_forbidden(traits):
    return any(all(traits.get(k) == v for k, v in rule.items()) for rule in FORBIDDEN_COMBOS)

def dna(traits):
    return "|".join(f"{k}:{traits[k]}" for k in TRAIT_ORDER)

def load_layer(trait_type, trait_name):
    if trait_name == "none":
        return None
    path = TRAITS_DIR / trait_type / f"{trait_name}.png"
    if not path.exists():
        raise FileNotFoundError(f"Missing trait file: {path}")
    img = Image.open(path).convert("RGBA")
    if img.size != CANVAS_SIZE:
        img = img.resize(CANVAS_SIZE, Image.Resampling.LANCZOS)
    return img

def compose(traits):
    canvas = Image.new("RGBA", CANVAS_SIZE, (0, 0, 0, 0))
    for trait_type in TRAIT_ORDER:
        layer = load_layer(trait_type, traits[trait_type])
        if layer:
            canvas.alpha_composite(layer)
    return canvas

def metadata(token_id, traits):
    return {
        "name": f"{COLLECTION_NAME} #{token_id}",
        "description": DESCRIPTION,
        "image": f"{IMAGE_BASE_URI}{token_id}.png",
        "edition": token_id,
        "dna": dna(traits),
        "attributes": [
            {
                "trait_type": trait_type.title(),
                "value": traits[trait_type].replace("_", " ").title()
            }
            for trait_type in TRAIT_ORDER
        ]
    }

def main():
    IMAGE_DIR.mkdir(parents=True, exist_ok=True)
    METADATA_DIR.mkdir(parents=True, exist_ok=True)

    used = set()
    token_id = 1
    attempts = 0

    while token_id <= EDITION_SIZE:
        attempts += 1
        if attempts > EDITION_SIZE * 100:
            raise RuntimeError("Too many duplicate attempts. Add more traits or reduce edition size.")

        traits = pick_traits()
        key = dna(traits)
        if key in used:
            continue

        used.add(key)
        img = compose(traits)
        img.save(IMAGE_DIR / f"{token_id}.png")

        with open(METADATA_DIR / f"{token_id}.json", "w", encoding="utf-8") as f:
            json.dump(metadata(token_id, traits), f, indent=2)

        print(f"Generated #{token_id}: {key}")
        token_id += 1

    print("Done.")

if __name__ == "__main__":
    main()
