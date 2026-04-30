# 🐱 Lucky Cat Syndicate - Complete NFT Project

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![Python Version](https://img.shields.io/badge/python-3.8%2B-blue.svg)](https://python.org)
[![Node.js Version](https://img.shields.io/badge/node.js-16%2B-green.svg)](https://nodejs.org)
[![Solidity Version](https://img.shields.io/badge/solidity-0.8.24-black.svg)](https://soliditylang.org)

A comprehensive NFT project combining advanced Python-based generation with modern Ethereum smart contracts for creating unique Maneki-neko lucky cat collectibles.

## ✨ Features

### 🎨 Python NFT Generator
- **Advanced Layering System** - Configurable trait layers with proper z-ordering
- **Rarity Engine** - Weighted trait selection with conflict resolution
- **Rules System** - Prevent invalid trait combinations
- **OpenSea Compatibility** - Standard metadata generation
- **Rarity Analysis** - Comprehensive reporting and scoring
- **Asset Validation** - Pre-generation asset checking
- **CLI Interface** - Easy-to-use command-line tools
- **IPFS Integration** - Built-in URI management

### 🔗 Smart Contract
- **ERC-721 Standard** - Compatible with all major marketplaces
- **Whitelist Minting** - Merkle tree-based allowlist system
- **Metadata Management** - Dynamic base URI support
- **Reveal Functionality** - Staged collection reveals
- **Owner Controls** - Secure admin functions
- **Gas Optimized** - Efficient contract operations

### 🛠️ Development Tools
- **Notion Integration** - Complete project management workspace
- **Postman Collection** - Professional API testing suite
- **CI/CD Ready** - Automated testing and deployment
- **Documentation** - Comprehensive guides and tutorials

## 🚀 Quick Start

### Prerequisites
- **Node.js** (v16+) for smart contract deployment
- **Python** (v3.8+) for NFT generation
- **IPFS client** (IPFS Desktop or CLI) for asset uploads

### Installation

```bash
# Clone the repository
git clone https://github.com/yourusername/lucky-cat-syndicate.git
cd lucky-cat-syndicate

# Install Node.js dependencies
npm install

# Setup environment variables
cp .env.example .env
# Edit .env with your RPC URLs and private key

# Install Python dependencies
cd nft-generator
pip install -r requirements.txt
cd ..
```

### Generate Your NFT Collection

```bash
# Validate assets and configuration
npm run generator:validate

# Generate the complete collection
npm run generator:generate

# Generate rarity analysis
npm run generator:rarity
```

### Deploy Smart Contract

```bash
# Compile the contract
npm run compile

# Deploy to Sepolia testnet
npm run deploy:sepolia

# Set metadata URI (edit scripts/setBaseURI.js first)
npm run set-base-uri:sepolia

# Reveal the collection
npm run reveal:sepolia
```

## 📁 Project Structure

```
LuckyCatSyndicate/
├── 🎨 nft-generator/          # Python NFT generation system
│   ├── assets/                # Layer artwork assets
│   ├── config/                # Trait and collection configuration
│   ├── output/                # Generated images and metadata
│   ├── generator.py           # Core generation logic
│   ├── metadata.py            # OpenSea metadata generation
│   ├── rarity.py              # Rarity analysis system
│   ├── validator.py           # Asset validation
│   ├── main.py               # CLI interface
│   └── requirements.txt       # Python dependencies
├── 🔗 contracts/              # Smart contracts
│   ├── LuckyCatNFT.sol       # Main NFT contract
│   └── README.md             # Contract documentation
├── 📜 scripts/                # Deployment and management scripts
│   ├── deploy.js             # Contract deployment
│   ├── setBaseURI.js         # Set metadata base URI
│   ├── reveal.js             # Reveal collection
│   ├── setSale.js            # Configure sale parameters
│   └── createMerkleRoot.js   # Generate whitelist merkle root
├── 📚 Documentation/
│   ├── README.md              # Main project documentation
│   ├── QUICK_START.md         # Quick start guide
│   ├── NOTION_INTEGRATION.md  # Notion workspace setup
│   ├── NOTION_TEMPLATES.md    # Notion templates
│   ├── POSTMAN_COLLECTION.json # API testing collection
│   └── POSTMAN_GUIDE.md      # Postman usage guide
├── 🔧 Configuration/
│   ├── hardhat.config.js     # Hardhat configuration
│   ├── package.json          # Node.js dependencies
│   ├── .env.example          # Environment variables template
│   └── .gitignore            # Git ignore rules
└── 📋 Project Management/
    └── whitelist.txt          # Whitelist addresses
```

## 🎯 Workflow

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

## 🛠️ Development Tools

### Notion Integration
Complete project management workspace with:
- **Asset tracking database** - Manage all NFT assets
- **Timeline management** - Phase-based project tracking
- **Budget monitoring** - Financial oversight
- **Team collaboration** - Role assignments and progress

[📖 Setup Guide](NOTION_INTEGRATION.md) | [📋 Templates](NOTION_TEMPLATES.md)

### Postman Testing
Professional API testing suite with:
- **Smart contract testing** - All contract functions
- **IPFS operations** - File upload and retrieval
- **Market integration** - OpenSea API testing
- **Transaction monitoring** - Real-time tracking

[📚 Import Guide](POSTMAN_GUIDE.md) | [🔗 Collection](POSTMAN_COLLECTION.json)

## 📖 Documentation

| Document | Description |
|----------|-------------|
| [README.md](README.md) | Complete project documentation |
| [QUICK_START.md](QUICK_START.md) | 5-minute setup guide |
| [NOTION_INTEGRATION.md](NOTION_INTEGRATION.md) | Notion workspace setup |
| [POSTMAN_GUIDE.md](POSTMAN_GUIDE.md) | API testing guide |
| [nft-generator/README.md](nft-generator/README.md) | Generator documentation |
| [contracts/README.md](contracts/README.md) | Smart contract docs |

## 🎮 CLI Commands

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

## 🎨 Asset Guidelines

- **Format**: PNG with transparency
- **Size**: 1024x1024 pixels (configurable)
- **Naming**: Match filenames to config/traits.json
- **Layers**: Background, Base, Fur, Eyes, Mouth, Collars, Outfits, Headgear, Props, Effects

## 🔧 Configuration

### Environment Variables (.env)
```env
# Ethereum RPC URLs
SEPOLIA_RPC_URL=https://sepolia.infura.io/v3/YOUR_PROJECT_ID
MAINNET_RPC_URL=https://mainnet.infura.io/v3/YOUR_PROJECT_ID

# Private key (never commit with real key)
PRIVATE_KEY=0x...

# Etherscan API key for verification
ETHERSCAN_API_KEY=YOUR_ETHERSCAN_API_KEY
```

### Collection Configuration
```json
{
  "name": "Lucky Cat Syndicate",
  "description": "A modern lucky cat collectible",
  "supply": 1000,
  "base_uri": "ipfs://REPLACE_WITH_CID/"
}
```

## 🧪 Testing

### Run Tests
```bash
# Test Python generator
npm run generator:validate

# Test smart contract
npm run test

# Test with Postman
# Import POSTMAN_COLLECTION.json and run tests
```

### Test Coverage
- ✅ Asset validation
- ✅ Generation pipeline
- ✅ Contract compilation
- ✅ Contract deployment
- ✅ IPFS integration
- ✅ API endpoints

## 🔐 Security

- **Never commit** private keys or sensitive data
- **Use testnet** before mainnet deployment
- **Verify contracts** before transactions
- **Keep whitelist** secure and private
- **Regular audits** of smart contracts

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Commit your changes (`git commit -m 'Add amazing feature'`)
4. Push to the branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

## 📄 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 🙏 Acknowledgments

- **OpenZeppelin** - Secure smart contract library
- **Hardhat** - Ethereum development environment
- **IPFS** - Decentralized storage
- **OpenSea** - NFT marketplace
- **Notion** - Project management platform
- **Postman** - API development platform

## 📞 Support

For issues and questions:
1. Check this README and documentation
2. Run `python main.py validate` to diagnose problems
3. Review generated reports in `output/reports/`
4. Open an issue on GitHub
5. Join our Discord community

## 🔗 Links

- **GitHub Repository**: https://github.com/yourusername/lucky-cat-syndicate
- **Documentation**: https://docs.luckycatsyndicate.com
- **Community**: https://discord.gg/luckycatsyndicate
- **Twitter**: https://twitter.com/luckycatsnft

---

**Built with ❤️ for the NFT community**

**Happy creating! 🐱✨**
