#!/bin/bash
# Lucky Cat Syndicate — Apply all fixes in one shot
# Run from your repo root: bash apply_fixes.sh

set -e

echo "🐱 Lucky Cat Syndicate — Applying fixes..."

# ── 1. Backup originals ─────────────────────────────────────────────────────
echo "  Backing up originals..."
cp nft-generator/config/traits.json nft-generator/config/traits.json.bak
cp nft-generator/generator.py nft-generator/generator.py.bak

# ── 2. Copy fixed traits.json ────────────────────────────────────────────────
echo "  Installing traits_FIXED.json → nft-generator/config/traits.json"
cp traits_FIXED.json nft-generator/config/traits.json

# ── 3. Patch generator.py — inject fixed methods ─────────────────────────────
echo "  Patching generator.py..."
python3 - << 'PYEOF'
import re

with open("nft-generator/generator.py", "r") as f:
    src = f.read()

# ── Patch 1: Add hero field to Trait dataclass ──────────────────────────────
src = src.replace(
    "    conflicts: Optional[List[str]] = None\n    required: Optional[List[str]] = None",
    "    conflicts: Optional[List[str]] = None\n    required: Optional[List[str]] = None\n    hero: bool = False"
)

# ── Patch 2: Add import math ────────────────────────────────────────────────
if "import math" not in src:
    src = src.replace("import json", "import json\nimport math")

# ── Patch 3: Insert CONFLICT_RULES constant after imports ──────────────────
conflict_rules = '''
CONFLICT_RULES = [
    {"if": {"05_Headgear": "Oni Mask"},        "then_none": ["06_Eyewear"]},
    {"if": {"05_Headgear": "Futuristic Visor"},"then_none": ["06_Eyewear"]},
    {"if": {"08_Outfit": "Full Samurai Armor"},"then_none": ["04_Collar"]},
    {"if": {"08_Outfit": "Cyberpunk Suit"},    "then_exclude": {"04_Collar": ["Red Rope Bell","Green Collar"]}},
]
'''
src = src.replace("class NFTGenerator:", conflict_rules + "\nclass NFTGenerator:")

# ── Patch 4: Replace _check_conflicts entirely ─────────────────────────────
old_check = re.search(
    r"    def _check_conflicts.*?return True  # No conflicts found",
    src, re.DOTALL
)
new_check = '''    def _is_trait_blocked(self, category, trait_name, selected_traits):
        for rule in CONFLICT_RULES:
            if not all(selected_traits.get(c)==v for c,v in rule["if"].items()):
                continue
            if "then_none" in rule and category in rule["then_none"] and trait_name != "None":
                return True
            if "then_exclude" in rule and trait_name in rule["then_exclude"].get(category, []):
                return True
        return False

    def _check_conflicts(self, selected_traits):
        return True  # kept for API compat; real logic in _is_trait_blocked'''
if old_check:
    src = src[:old_check.start()] + new_check + src[old_check.end():]

# ── Patch 5: Replace _calculate_rarity_score ──────────────────────────────
old_score = re.search(
    r"    def _calculate_rarity_score.*?return \(selected_weight.*?\n",
    src, re.DOTALL
)
new_score = '''    def _calculate_rarity_score(self, traits):
        """Information entropy rarity: higher score = rarer combo."""
        score = 0.0
        for category, trait_name in traits.items():
            if category not in self.traits:
                continue
            cat_traits = self.traits[category]
            total_w = sum(t.weight for t in cat_traits)
            if total_w == 0:
                continue
            sel_w = next((t.weight for t in cat_traits if t.name == trait_name), 1)
            freq = max(sel_w / total_w, 1e-10)
            score += -math.log2(freq)
        return round(score, 4)
'''
if old_score:
    src = src[:old_score.start()] + new_score + src[old_score.end():]

with open("nft-generator/generator.py", "w") as f:
    f.write(src)

print("  ✅ generator.py patched")
PYEOF

# ── 4. Create GitHub Actions workflow directory ───────────────────────────────
echo "  Installing GitHub Actions workflow..."
mkdir -p .github/workflows
cp notion_sync.yml .github/workflows/sync-notion-traits.yml

# ── 5. Install Notion sync script ────────────────────────────────────────────
echo "  Installing Notion sync script..."
cp sync_notion_traits.py scripts/sync_notion_traits.py

# ── 6. Stage everything ──────────────────────────────────────────────────────
echo "  Staging changes..."
git add nft-generator/config/traits.json
git add nft-generator/generator.py
git add .github/workflows/sync-notion-traits.yml
git add scripts/sync_notion_traits.py

git status

echo ""
echo "✅ All fixes staged. Review changes then run:"
echo "   git commit -m \'fix: align trait library + generator to Notion spec\'"
echo "   git push origin master"
echo ""
echo "⚠️  Before pushing, add these GitHub Secrets:"
echo "   NOTION_TOKEN       → your Notion integration token"
echo "   NOTION_DATABASE_ID → ca150c10-20fd-47ac-91fe-ecc295303ea8"
