#!/bin/bash
# Lucky Cat Syndicate — Full local setup from scratch
# Run once after cloning: bash setup.sh
set -e

echo "🐱 Lucky Cat Syndicate — Full Setup"
echo "======================================"

# ── Clone check ──────────────────────────────────────────────────────────────
if [ ! -f "package.json" ]; then
  echo "❌ Run this from the repo root (where package.json lives)"
  exit 1
fi

# ── Python env ───────────────────────────────────────────────────────────────
echo ""
echo "📦 Setting up Python environment..."
python3 -m venv .venv
source .venv/bin/activate
pip install -q --upgrade pip
pip install -q -r nft-generator/requirements.txt
pip install -q requests  # for Notion sync

# ── Node env ─────────────────────────────────────────────────────────────────
echo ""
echo "📦 Installing Node.js dependencies..."
npm install --silent

# ── .env setup ───────────────────────────────────────────────────────────────
echo ""
if [ ! -f ".env" ]; then
  cp .env.example .env
  echo "⚠️  Created .env from .env.example — fill in your keys:"
  echo "   SEPOLIA_RPC_URL, PRIVATE_KEY, ETHERSCAN_API_KEY"
  echo "   NOTION_TOKEN, NOTION_DATABASE_ID"
else
  echo "✅ .env already exists"
fi

# ── Asset folder structure ────────────────────────────────────────────────────
echo ""
echo "📁 Creating asset folder structure..."
cd nft-generator/assets
for slot in 01_Base_Fur 02_Eyes 03_Expression 04_Collar 05_Headgear \
            06_Eyewear 07_Mouth_Prop 08_Outfit 09_Effects 10_Background; do
  for rarity in Common Uncommon Rare Legendary; do
    mkdir -p "${slot}/${rarity}"
  done
done
cd ../..

# ── Sync traits from Notion ───────────────────────────────────────────────────
echo ""
if [ -n "$NOTION_TOKEN" ]; then
  echo "🔄 Syncing trait library from Notion..."
  python3 scripts/sync_notion_traits.py
else
  echo "⚠️  NOTION_TOKEN not set — skipping Notion sync"
  echo "   Run manually: NOTION_TOKEN=xxx python3 scripts/sync_notion_traits.py"
fi

# ── Validate setup ────────────────────────────────────────────────────────────
echo ""
echo "🔍 Validating setup..."
source .venv/bin/activate
cd nft-generator
python main.py status || true
cd ..

# ── Compile contracts ─────────────────────────────────────────────────────────
echo ""
echo "⚙️  Compiling smart contracts..."
npm run compile

echo ""
echo "======================================"
echo "✅ Setup complete!"
echo ""
echo "Next steps:"
echo "  1. Add your artwork PNGs to nft-generator/assets/<slot>/<rarity>/"
echo "  2. Run: source .venv/bin/activate && cd nft-generator"
echo "  3. Run: python main.py validate"
echo "  4. Run: python main.py generate --supply 10  (test run)"
echo "  5. Deploy: npm run deploy:sepolia"
echo ""
echo "GitHub Actions auto-sync:"
echo "  Add NOTION_TOKEN + NOTION_DATABASE_ID to repo Secrets"
echo "  Workflow runs daily at 6am UTC, or trigger manually"
