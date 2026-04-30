# Lucky Cat Syndicate - Quick Start Guide

Get your NFT project running in minutes with this step-by-step guide.

## Prerequisites

- **Node.js** (v16+) for smart contract deployment
- **Python** (v3.8+) for NFT generation
- **IPFS client** (IPFS Desktop or CLI) for asset uploads

## Step 1: Setup Environment

```bash
# Install Node.js dependencies
npm install

# Setup environment variables
cp .env.example .env
# Edit .env with your RPC URLs and private key

# Install Python dependencies
cd nft-generator
pip install -r requirements.txt
```

## Step 2: Prepare Assets

1. Create transparent PNG assets (1024x1024) for each trait
2. Place assets in `nft-generator/assets/[trait_name]/`
3. Configure traits in `nft-generator/config/traits.json`

## Step 3: Generate NFT Collection

```bash
# From project root
npm run generator:validate  # Check assets
npm run generator:generate # Generate collection
npm run generator:rarity   # Rarity analysis
```

## Step 4: Upload to IPFS

```bash
# Upload images
ipfs add -r nft-generator/output/images/

# Update metadata with image CID
cd nft-generator
python main.py update-ipfs YOUR_IMAGE_CID

# Upload metadata
ipfs add -r nft-generator/output/metadata/
```

## Step 5: Deploy Smart Contract

```bash
# Compile contract
npm run compile

# Deploy to Sepolia testnet
npm run deploy:sepolia

# Set metadata URI (edit scripts/setBaseURI.js first)
npm run set-base-uri:sepolia

# Reveal collection
npm run reveal:sepolia
```

## Step 6: Setup Whitelist (Optional)

```bash
# Add addresses to whitelist.txt (one per line)
npm run merkle  # Generate merkle root
```

## Complete Workflow Commands

```bash
# Full project setup
npm install && cd nft-generator && pip install -r requirements.txt && cd ..

# Generate collection
npm run generator:validate && npm run generator:generate

# Deploy and configure
npm run compile && npm run deploy:sepolia && npm run set-base-uri:sepolia && npm run reveal:sepolia
```

## Project Status Check

```bash
# Check Python generator status
npm run generator:status

# Check contract compilation
npm run compile
```

## Next Steps

- Test on Sepolia before mainnet deployment
- Configure your whitelist if using allowlist minting
- Set up your website frontend for minting
- Plan your marketing and community strategy

## Need Help?

- Check the main README.md for detailed documentation
- Review individual module READMEs in `nft-generator/` and `contracts/`
- Run validation commands to diagnose issues

**Happy creating! 🐱✨**
