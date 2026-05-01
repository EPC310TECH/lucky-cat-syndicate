# 🐱 Lucky Cat Syndicate - Complete NFT Project

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![Python Version](https://img.shields.io/badge/python-3.8%2B-blue.svg)](https://python.org)
[![Node.js Version](https://img.shields.io/badge/node.js-16%2B-green.svg)](https://nodejs.org)
[![Solidity Version](https://img.shields.io/badge/solidity-0.8.24-black.svg)](https://soliditylang.org)

A comprehensive NFT project combining advanced Python-based generation with modern Ethereum smart contracts for creating unique Maneki-neko lucky cat collectibles.

## Project Overview

This project includes:
- **Advanced Python NFT Generator** - Sophisticated layered artwork generation with rarity analysis
- **Ethereum Smart Contract** - Modern NFT contract with whitelist, minting, and metadata management
- **Complete Workflow** - From asset creation to contract deployment

## Quick Start

### 1. Setup Python Environment
```bash
# Navigate to the generator
cd nft-generator

# Install dependencies
pip install -r requirements.txt

# Validate your setup
python main.py status
```

### 2. Setup Smart Contract Environment
```bash
# Install Node.js dependencies
npm install

# Copy environment file
cp .env.example .env
# Edit .env with your RPC URLs and private key

# Compile the contract
npm run compile
```

### 3. Generate Your NFT Collection
```bash
# Prepare your assets in nft-generator/assets/
# Configure traits in nft-generator/config/

# Validate assets
python main.py validate

# Generate collection
python main.py generate
```

### 4. Deploy to Testnet
```bash
# Deploy to Sepolia testnet
npm run deploy:sepolia

# After uploading assets to IPFS, set base URI
npm run set-base-uri:sepolia

# Reveal the collection
npm run reveal:sepolia
```

## Project Structure

```
LuckyCatSyndicate/
├── nft-generator/          # Python NFT generation system
│   ├── assets/            # Layer artwork assets
│   ├── config/            # Trait and collection configuration
│   ├── output/            # Generated images and metadata
│   ├── generator.py       # Core generation logic
│   ├── metadata.py        # OpenSea metadata generation
│   ├── rarity.py          # Rarity analysis system
│   ├── validator.py       # Asset validation
│   ├── main.py           # CLI interface
│   └── contract_generator.py # Simple contract-compatible generator
├── contracts/             # Smart contracts
│   └── LuckyCatNFT.sol   # Main NFT contract
├── scripts/              # Deployment and management scripts
│   ├── deploy.js         # Contract deployment
│   ├── setBaseURI.js     # Set metadata base URI
│   ├── reveal.js         # Reveal collection
│   ├── setSale.js        # Configure sale parameters
│   └── createMerkleRoot.js # Generate whitelist merkle root
├── hardhat.config.js     # Hardhat configuration
├── package.json          # Node.js dependencies
├── whitelist.txt         # Whitelist addresses (one per line)
└── .env.example          # Environment variables template
```

## Detailed Workflow

### Phase 1: Asset Preparation
1. Create transparent PNG assets (1024x1024) for each trait layer
2. Place assets in `nft-generator/assets/[layer_name]/`
3. Configure traits and rarity in `nft-generator/config/traits.json`
4. Set collection metadata in `nft-generator/config/collection.json`

### Phase 2: Generation
```bash
cd nft-generator
python main.py validate    # Check assets and configuration
python main.py generate    # Generate images and metadata
python main.py rarity       # Generate rarity analysis
```

### Phase 3: IPFS Upload
1. Upload `nft-generator/output/images/` to IPFS
2. Update metadata with image CID:
   ```bash
   python main.py update-ipfs YOUR_IMAGE_CID
   ```
3. Upload `nft-generator/output/metadata/` to IPFS
4. Note your metadata CID for contract configuration

### Phase 4: Contract Deployment
```bash
# Deploy to Sepolia testnet first
npm run deploy:sepolia

# Configure with your metadata CID
# Edit scripts/setBaseURI.js with your metadata CID
npm run set-base-uri:sepolia

# When ready, reveal the collection
npm run reveal:sepolia
```

### Phase 5: Whitelist Setup (Optional)
1. Add addresses to `whitelist.txt` (one per line)
2. Generate merkle root:
   ```bash
   npm run merkle
   ```
3. Use the generated merkle root in your contract

## Python Generator Features

- **Advanced Layering System**: Configurable trait layers with proper z-ordering
- **Rarity Engine**: Weighted trait selection with conflict resolution
- **Rules System**: Prevent invalid trait combinations
- **OpenSea Compatibility**: Standard metadata generation
- **Rarity Analysis**: Comprehensive reporting and scoring
- **Asset Validation**: Pre-generation checking and error reporting
- **IPFS Integration**: Built-in URI management

## Smart Contract Features

- **ERC-721 Standard**: Compatible with all major marketplaces
- **Whitelist Minting**: Merkle tree-based allowlist
- **Metadata Management**: Dynamic base URI support
- **Reveal Functionality**: Staged collection reveals
- **Owner Controls**: Secure admin functions
- **Gas Optimized**: Efficient contract operations

## Configuration

### Python Generator Configuration

**nft-generator/config/traits.json** - Define traits and rarity:
```json
{
  "fur": [
    {"name": "White", "file": "white.png", "weight": 40},
    {"name": "Black", "file": "black.png", "weight": 25}
  ]
}
```

**nft-generator/config/collection.json** - Collection metadata:
```json
{
  "name": "Lucky Cat Syndicate",
  "description": "A modern lucky cat collectible",
  "supply": 1000,
  "base_uri": "ipfs://REPLACE_WITH_CID/"
}
```

### Smart Contract Configuration

**.env** - Environment variables:
```env
SEPOLIA_RPC_URL=https://sepolia.infura.io/v3/YOUR_PROJECT_ID
PRIVATE_KEY=0x...
ETHERSCAN_API_KEY=YOUR_API_KEY
```

## CLI Commands

### Python Generator
```bash
python main.py generate [--supply N]    # Generate collection
python main.py validate                  # Validate assets
python main.py rarity                    # Rarity analysis
python main.py update-ipfs <CID>         # Update IPFS URIs
python main.py clean                     # Clean outputs
python main.py status                    # Project status
```

### Smart Contract
```bash
npm run compile                          # Compile contracts
npm run test                            # Run tests
npm run deploy:sepolia                  # Deploy to Sepolia
npm run deploy:mainnet                  # Deploy to mainnet
npm run set-base-uri:sepolia            # Set metadata URI
npm run reveal:sepolia                  # Reveal collection
npm run merkle                          # Generate whitelist root
```

## Asset Guidelines

- **Format**: PNG with transparency
- **Size**: 1024x1024 pixels (configurable)
- **Naming**: Match filenames to config/traits.json
- **Layers**: Background, Base, Fur, Eyes, Mouth, Collars, Outfits, Headgear, Props, Effects

## Security Notes

- Never commit private keys or sensitive data
- Use testnet before mainnet deployment
- Verify contract addresses before transactions
- Keep whitelist secure and private

## Troubleshooting

### Common Issues

**Generation fails**: Run `python main.py validate` to check assets
**Contract deployment fails**: Check .env configuration and network settings
**Metadata not showing**: Verify IPFS CID and base URI configuration

### Getting Help

1. Check individual README files in each module
2. Run validation commands to diagnose issues
3. Review generated reports in output directories
4. Check error logs for detailed information

---

**Happy creating! 🐱✨**
