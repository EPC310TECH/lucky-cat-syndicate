# Lucky Cat Syndicate Smart Contracts

Modern Ethereum smart contracts for the Lucky Cat Syndicate NFT collection.

**This is part of the complete Lucky Cat Syndicate project** - see the main project README for the full workflow including NFT generation.

## Contract Features

- **ERC-721 Standard**: Compatible with OpenSea and other marketplaces
- **Whitelist Minting**: Merkle tree-based allowlist system
- **Metadata Management**: Dynamic base URI support
- **Reveal Functionality**: Staged collection reveals
- **Owner Controls**: Secure admin functions
- **Gas Optimized**: Efficient contract operations

## Quick Start

1. **Install dependencies**:
   ```bash
   npm install
   ```

2. **Configure environment**:
   ```bash
   cp .env.example .env
   # Edit .env with your RPC URLs and private key
   ```

3. **Compile contract**:
   ```bash
   npm run compile
   ```

4. **Deploy to testnet**:
   ```bash
   npm run deploy:sepolia
   ```

## Available Scripts

- `npm run compile` - Compile smart contracts
- `npm run test` - Run contract tests
- `npm run deploy:sepolia` - Deploy to Sepolia testnet
- `npm run deploy:mainnet` - Deploy to Ethereum mainnet
- `npm run set-base-uri:sepolia` - Set metadata base URI on Sepolia
- `npm run reveal:sepolia` - Reveal collection on Sepolia
- `npm run merkle` - Generate whitelist merkle root

## Contract Structure

### LuckyCatNFT.sol

The main NFT contract includes:

- **Minting Functions**:
  - `mintWhitelist()` - Whitelist minting with merkle proof
  - `mintPublic()` - Public minting (when enabled)

- **Metadata Functions**:
  - `setBaseURI()` - Set the base URI for metadata
  - `reveal()` - Reveal the collection

- **Admin Functions**:
  - `setMerkleRoot()` - Set whitelist merkle root
  - `setSale()` - Configure sale parameters
  - `withdraw()` - Withdraw collected funds

## Deployment Workflow

1. **Generate NFTs** using the Python generator first
2. **Upload images** to IPFS and note the CID
3. **Update metadata** with the image CID
4. **Upload metadata** to IPFS and note the CID
5. **Deploy contract** using the deployment script
6. **Set base URI** to point to your metadata CID
7. **Reveal collection** when ready

## Configuration

### Environment Variables (.env)

```env
# Ethereum RPC URLs
SEPOLIA_RPC_URL=https://sepolia.infura.io/v3/YOUR_INFURA_PROJECT_ID
MAINNET_RPC_URL=https://mainnet.infura.io/v3/YOUR_INFURA_PROJECT_ID

# Private key (never commit with real key)
PRIVATE_KEY=0x...

# Etherscan API key for verification
ETHERSCAN_API_KEY=YOUR_ETHERSCAN_API_KEY
```

### Whitelist Setup

1. Create `whitelist.txt` with one wallet address per line
2. Generate merkle root:
   ```bash
   npm run merkle
   ```
3. Use the generated root in your contract deployment

## Security Notes

- Always test on Sepolia before mainnet deployment
- Never commit private keys or sensitive data
- Verify contract addresses before interacting
- Use proper access controls for admin functions

## Integration with Python Generator

The contract is designed to work seamlessly with the Python NFT generator:

1. Generate images and metadata using `nft-generator/`
2. Upload to IPFS and update URIs
3. Deploy contract and configure with your metadata CID
4. Mint your NFT collection

See the main project README for the complete integrated workflow.
