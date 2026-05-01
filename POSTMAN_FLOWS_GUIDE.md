# Postman Flows Import Guide

Complete guide to importing and using the Lucky Cat Syndicate Postman flows for NFT project testing.

## 🚀 Quick Import

### Step 1: Import the Flow Collection
1. **Open Postman**
2. **Click "Import"** (top left button)
3. **Select "File" tab**
4. **Choose file**: `POSTMAN_FLOWS.json`
5. **Click "Import"**

### Step 2: Set Up Environment
1. **Click "Environments"** tab
2. **Create new environment** called "Lucky Cat Syndicate"
3. **Add these variables**:

```json
{
  "CONTRACT_ADDRESS": "0x1234567890123456789012345678901234567890",
  "RPC_URL": "https://sepolia.infura.io/v3/YOUR_PROJECT_ID",
  "IPFS_API_URL": "http://localhost:5001",
  "IPFS_GATEWAY_URL": "https://ipfs.io",
  "OPENSEA_API_KEY": "your_opensea_api_key",
  "ETHERSCAN_API_KEY": "your_etherscan_api_key",
  "COLLECTION_SLUG": "lucky-cat-syndicate",
  "TOKEN_ID": "1",
  "WALLET_ADDRESS": "0x...",
  "SIGNED_MINT_TRANSACTION": "0x...",
  "PINATA_API_KEY": "your_pinata_api_key",
  "PINATA_SECRET_KEY": "your_pinata_secret_key"
}
```

## 📋 Available Flows

### 1. 🔍 Health Check Flow
**Purpose**: Verify all systems are working
**Tests**: ETH price, gas price, contract connectivity
**When to use**: Initial setup and daily health checks

### 2. 📤 IPFS Test Flow
**Purpose**: Test IPFS upload and retrieval
**Tests**: IPFS version, file upload, file retrieval, pinning
**When to use**: Testing IPFS integration

### 3. 🎯 Contract Interaction Flow
**Purpose**: Test smart contract read operations
**Tests**: Collection info, total supply, mint price, token URI
**When to use**: After contract deployment

### 4. 🎨 Minting Test Flow
**Purpose**: Complete minting workflow
**Tests**: Balance check, mint transaction, confirmation, verification
**When to use**: Testing minting functionality

### 5. 📊 Market Monitoring Flow
**Purpose**: Monitor market data and performance
**Tests**: OpenSea stats, listings, ETH price
**When to use**: Ongoing collection monitoring

## 🎯 Running Your First Flow

### Health Check Flow (Easiest Start)

1. **Select environment**: "Lucky Cat Syndicate"
2. **Open "🔍 Health Check Flow"**
3. **Click "Run"** (top right)
4. **Watch the progress** as each request executes
5. **Check results** in the console

**Expected Results**:
- ✅ ETH price retrieved (current USD price)
- ✅ Gas prices retrieved (Safe, Standard, Fast)
- ✅ Contract info (if deployed) or error message

## 🛠️ Flow Customization

### Environment Variable Updates

**For Contract Testing**:
```bash
CONTRACT_ADDRESS = "0x..."  # Your deployed contract address
RPC_URL = "https://sepolia.infura.io/v3/YOUR_PROJECT_ID"
```

**For IPFS Testing**:
```bash
IPFS_API_URL = "http://localhost:5001"  # Local IPFS node
IPFS_GATEWAY_URL = "https://ipfs.io"     # Public gateway
```

**For Market Testing**:
```bash
OPENSEA_API_KEY = "your_api_key"
COLLECTION_SLUG = "your-collection-slug"
```

### Flow Modifications

**Add Delays**:
```javascript
// Add delay between requests
pm.sendRequest({
    url: 'https://httpbin.org/delay/3',
    method: 'GET'
}, function (err, res) {
    console.log('Delay completed');
});
```

**Add Conditions**:
```javascript
// Conditional execution
if (pm.environment.get("mint_success") === true) {
    // Continue with verification
} else {
    // Handle failure
}
```

## 🔍 Troubleshooting

### Common Issues

#### 1. Contract Address Not Found
**Error**: `Contract not deployed or invalid address`
**Solution**: 
- Verify contract is deployed to the correct network
- Check CONTRACT_ADDRESS environment variable
- Ensure RPC URL matches deployment network

#### 2. IPFS Connection Failed
**Error**: `IPFS is not running`
**Solution**:
- Start IPFS daemon: `ipfs daemon`
- Check IPFS_API_URL environment variable
- Verify port 5001 is accessible

#### 3. API Key Issues
**Error**: `401 Unauthorized` or `Invalid API key`
**Solution**:
- Verify API keys are correct
- Check API key permissions
- Ensure keys have required access

#### 4. Transaction Failures
**Error**: `Transaction failed` or `Insufficient funds`
**Solution**:
- Check wallet balance
- Verify gas price settings
- Ensure contract functions are accessible

### Debugging Tips

**Enable Console Logging**:
```javascript
// Add to test scripts
console.log('Request: ' + pm.info.requestName);
console.log('Response: ' + pm.response.code);
console.log('Environment: ' + pm.info.environmentName);
```

**Check Response Data**:
```javascript
// Log full response
console.log('Response body: ' + pm.response.json());
```

**Verify Environment Variables**:
```javascript
// Check current environment
console.log('Contract Address: ' + pm.environment.get('CONTRACT_ADDRESS'));
console.log('RPC URL: ' + pm.environment.get('RPC_URL'));
```

## 📊 Advanced Flow Features

### Error Handling
```javascript
pm.test("Handle errors gracefully", function () {
    if (pm.response.code !== 200) {
        console.log('Request failed: ' + pm.response.code);
        // Set error state
        pm.environment.set('last_error', pm.response.code);
    }
});
```

### Data Extraction
```javascript
// Extract data for subsequent requests
const response = pm.response.json();
pm.environment.set('extracted_value', response.data.value);
```

### Conditional Logic
```javascript
// Skip requests based on conditions
if (pm.environment.get('skip_optional') === 'true') {
    pm.globals.set('skipRequest', true);
}
```

## 🚀 Production Usage

### Automation
- **Schedule flows** to run automatically
- **Monitor results** with Postman monitors
- **Integrate with CI/CD** pipelines
- **Set up alerts** for failures

### Monitoring
- **Track response times** for performance
- **Monitor success rates** for reliability
- **Log errors** for debugging
- **Generate reports** for stakeholders

### Scaling
- **Use environments** for different networks
- **Create multiple flows** for different use cases
- **Integrate with external tools**
- **Build custom dashboards**

## 📱 Flow Templates

### Template 1: Quick Health Check
```
ETH Price → Gas Price → Contract Status
```

### Template 2: Full Contract Test
```
Contract Info → Total Supply → Mint Price → Token URI
```

### Template 3: Complete Minting
```
Balance Check → Mint → Wait → Verify → Get Token URI
```

### Template 4: Market Monitor
```
OpenSea Stats → Listings → ETH Price → Summary
```

## 🎯 Best Practices

### Organization
- **Use descriptive names** for flows and requests
- **Group related flows** in folders
- **Add clear descriptions** for each step
- **Use consistent naming** conventions

### Performance
- **Minimize sequential requests** where possible
- **Use appropriate delays** for blockchain operations
- **Cache responses** when appropriate
- **Monitor response times** regularly

### Security
- **Never commit** API keys to version control
- **Use environment variables** for sensitive data
- **Rotate API keys** regularly
- **Limit permissions** for API keys

---

**Your Lucky Cat Syndicate flows are ready for testing! 🐱✨**

**Start with the Health Check Flow to verify everything is working correctly.**
