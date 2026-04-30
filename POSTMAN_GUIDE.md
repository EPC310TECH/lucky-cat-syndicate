# Postman Integration Guide for Lucky Cat Syndicate

Complete guide to using Postman for testing and managing your NFT project APIs, including smart contract interactions, IPFS operations, and marketplace integrations.

## 🚀 Quick Start

### 1. Import the Collection
1. Open Postman
2. Click "Import" in the top left
3. Select "Link" or "File"
4. Import `POSTMAN_COLLECTION.json`
5. Set up your environment variables

### 2. Configure Environment
Create an environment with these variables:
- `CONTRACT_ADDRESS` - Your deployed contract address
- `RPC_URL` - Ethereum RPC endpoint (Infura/Alchemy)
- `IPFS_API_URL` - IPFS node API endpoint
- `OPENSEA_API_KEY` - OpenSea API key
- `ETHERSCAN_API_KEY` - Etherscan API key

## 📋 Collection Overview

The Postman collection is organized into 5 main folders:

### 🔗 Smart Contract API
**Read Operations** - Query contract state
- Get contract info (owner, name, symbol)
- Get collection details
- Get total supply
- Get mint price
- Get token URI (metadata)
- Get token owner

### 🚀 Transaction API  
**Write Operations** - Send transactions
- Mint to public sale
- Mint with whitelist proof
- Set base URI (metadata)
- Reveal collection

### 📦 IPFS API
**File Storage** - Manage IPFS operations
- Upload single files
- Upload directories
- Retrieve files
- Pin with Pinata

### 📊 Market APIs
**Marketplace Integration** - OpenSea operations
- Get collection data
- Get statistics
- Get active listings

### 🔧 Utility APIs
**Helper Functions** - Blockchain utilities
- Get ETH price
- Get gas prices
- Get transaction details
- Get transaction receipts

## 🔧 Environment Setup

### Required Environment Variables

```json
{
  "CONTRACT_ADDRESS": "0x1234567890123456789012345678901234567890",
  "RPC_URL": "https://sepolia.infura.io/v3/YOUR_PROJECT_ID",
  "IPFS_API_URL": "http://localhost:5001",
  "IPFS_GATEWAY_URL": "https://ipfs.io",
  "PINATA_API_URL": "https://api.pinata.com",
  "OPENSEA_API_KEY": "your_opensea_api_key",
  "ETHERSCAN_API_KEY": "your_etherscan_api_key",
  "COLLECTION_SLUG": "lucky-cat-syndicate",
  "TOKEN_ID": "1",
  "TX_HASH": "0x..."
}
```

### Multiple Environments Setup

Create separate environments for:
- **Development** - Local testing
- **Testnet** - Sepolia testing
- **Mainnet** - Production deployment

## 🎯 Common Workflows

### 1. Contract Deployment Testing

```bash
# Test contract after deployment
1. Get Contract Info → Verify deployment
2. Get Collection Info → Check metadata
3. Get Total Supply → Verify initial state
4. Get Mint Price → Check pricing
```

### 2. IPFS Upload Workflow

```bash
# Upload assets to IPFS
1. Upload File → Test single file upload
2. Upload Directory → Batch upload images
3. Get File → Verify upload
4. Pin File → Ensure persistence
```

### 3. Minting Test Flow

```bash
# Test minting process
1. Get Mint Price → Check current price
2. Mint Public → Test public mint
3. Get Transaction → Verify transaction
4. Get Token URI → Check metadata
5. Get Owner Of → Verify ownership
```

### 4. Marketplace Integration

```bash
# Test OpenSea integration
1. Get Collection Data → Verify listing
2. Get Statistics → Check performance
3. Get Listings → Monitor sales
```

## 🔍 Testing Scenarios

### Smart Contract Testing

#### Read Operations Test
```javascript
// Test: Get Contract Info
pm.test("Contract has valid address", function () {
    const response = pm.response.json();
    pm.expect(response.result).to.not.be.null;
});

pm.test("Owner address is valid", function () {
    const response = pm.response.json();
    const owner = response.result;
    pm.expect(owner).to.match(/^0x[a-fA-F0-9]{40}$/);
});
```

#### Write Operations Test
```javascript
// Test: Mint Transaction
pm.test("Transaction hash is valid", function () {
    const response = pm.response.json();
    pm.expect(response.result).to.match(/^0x[a-fA-F0-9]{64}$/);
});

pm.test("Transaction sent successfully", function () {
    const response = pm.response.json();
    pm.expect(response.result).to.not.be.null;
});
```

### IPFS Testing

#### File Upload Test
```javascript
pm.test("File uploaded successfully", function () {
    const response = pm.response.json();
    pm.expect(response.Hash).to.not.be.undefined;
    pm.expect(response.Hash).to.match(/^[Qm][a-zA-Z0-9]{44}$/);
});
```

#### File Retrieval Test
```javascript
pm.test("File retrieved successfully", function () {
    pm.response.to.have.status(200);
    pm.expect(pm.response.headers.get("Content-Type")).to.include("application/json");
});
```

## 📊 Advanced Features

### 1. Automated Testing

Use Postman's Collection Runner for:
- **Batch testing** multiple endpoints
- **Load testing** contract functions
- **Regression testing** after updates
- **Integration testing** full workflows

### 2. Monitor Performance

Set up monitors for:
- **Contract availability** - Uptime testing
- **IPFS connectivity** - Storage health
- **Market data** - Price tracking
- **Gas prices** - Cost optimization

### 3. API Documentation

Generate documentation:
- **Auto-generated docs** from collection
- **Custom examples** for each endpoint
- **Authentication guides** for APIs
- **Error handling** documentation

## 🔐 Security Best Practices

### API Key Management
- **Environment variables** - Never hardcode keys
- **Secure storage** - Use Postman vault
- **Rotation schedule** - Regular key updates
- **Access control** - Limit key permissions

### Transaction Testing
- **Testnet first** - Never test on mainnet
- **Small amounts** - Minimal test transactions
- **Gas estimation** - Check costs before sending
- **Recovery plans** - Handle failed transactions

### Data Validation
- **Input sanitization** - Validate all inputs
- **Response checking** - Verify response formats
- **Error handling** - Graceful failure handling
- **Logging** - Track all API calls

## 🚀 Integration Examples

### 1. Webhook Testing

```javascript
// Test webhook response
pm.test("Webhook received", function () {
    const response = pm.response.json();
    pm.expect(response.status).to.eql("success");
});
```

### 2. Batch Operations

```javascript
// Batch minting test
const tokenIds = [1, 2, 3, 4, 5];
tokenIds.forEach(id => {
    pm.variables.set("TOKEN_ID", id);
    // Send mint request
});
```

### 3. Price Monitoring

```javascript
// Monitor ETH price changes
const currentPrice = pm.response.json().ethereum.usd;
const previousPrice = pm.variables.get("PREVIOUS_ETH_PRICE");
if (previousPrice) {
    const change = ((currentPrice - previousPrice) / previousPrice) * 100;
    console.log(`ETH price change: ${change.toFixed(2)}%`);
}
pm.variables.set("PREVIOUS_ETH_PRICE", currentPrice);
```

## 📱 Mobile Testing

### Postman Mobile App
- **On-the-go testing** - Test from mobile
- **Push notifications** - Monitor results
- **Offline sync** - Work without internet
- **Touch gestures** - Mobile-friendly interface

### API Testing from Mobile
- **Contract queries** - Check collection status
- **Market monitoring** - Track sales
- **Gas optimization** - Find best times
- **Transaction tracking** - Monitor mints

## 🔗 Third-Party Integrations

### 1. CI/CD Pipeline

```yaml
# GitHub Actions example
- name: Run Postman Tests
  uses: postman/newman-action@v1
  with:
    collection: POSTMAN_COLLECTION.json
    environment: production.postman_environment.json
```

### 2. Slack Notifications

```javascript
// Send test results to Slack
if (pm.response.code === 200) {
    // Send success message to Slack
} else {
    // Send error alert to Slack
}
```

### 3. Data Visualization

- **Grafana integration** - Visualize metrics
- **Google Sheets** - Store test results
- **Tableau** - Advanced analytics
- **Power BI** - Business intelligence

## 🛠️ Troubleshooting

### Common Issues

#### 1. RPC Connection Errors
```bash
# Solution: Check RPC URL and API key
- Verify Infura/Alchemy project ID
- Check network connectivity
- Validate API key permissions
```

#### 2. Contract Not Found
```bash
# Solution: Verify contract address
- Check contract deployment
- Verify network (testnet vs mainnet)
- Confirm address format
```

#### 3. IPFS Upload Failures
```bash
# Solution: Check IPFS node
- Verify IPFS daemon running
- Check file permissions
- Confirm API endpoint
```

#### 4. API Rate Limits
```bash
# Solution: Handle rate limiting
- Implement exponential backoff
- Use multiple API keys
- Cache responses when possible
```

### Debugging Tools

- **Console logging** - Detailed request/response logs
- **Network monitoring** - Track API calls
- **Error analysis** - Identify failure patterns
- **Performance metrics** - Monitor response times

## 📚 Additional Resources

### Documentation
- [Postman Learning Center](https://learning.postman.com/)
- [Ethereum API Documentation](https://docs.ethereum.org/)
- [IPFS API Reference](https://docs.ipfs.io/)
- [OpenSea API Guide](https://docs.opensea.io/)

### Community
- [Postman Community](https://community.postman.com/)
- [Ethereum Developers](https://ethereum.org/developers/)
- [IPFS Community](https://discuss.ipfs.io/)
- [NFT Developer Discord](https://discord.gg/nftdev)

---

**Ready to test your NFT project like a pro! 🚀**
