# Postman Flow Automation Guide

Complete guide to automatically setting up Lucky Cat Syndicate Postman flows using the automation script.

## 🚀 One-Click Flow Creation

### Method 1: Postman Console (Recommended)

1. **Import the collection** first:
   - Import `POSTMAN_FLOWS_CORRECTED.json`
   - Set up environment variables

2. **Open Postman Console**:
   - Press `Ctrl+Alt+C` (Windows/Linux)
   - Press `Cmd+Option+C` (Mac)

3. **Run the automation script**:
   ```javascript
   // Copy and paste this into the console:
   fetch('file:///path/to/postman_flow_automation.js')
     .then(response => response.text())
     .then(code => eval(code))
     .then(() => runAutomation())
     .catch(console.error);
   ```

   **Or simpler** - Copy the entire content of `postman_flow_automation.js` and paste it into the console, then press Enter.

### Method 2: Postman Sandbox

1. **Create a new request** called "Flow Automation"
2. **Set method to POST**
3. **Go to Pre-request Script tab**
4. **Paste the automation script**
5. **Send the request** to trigger the script

### Method 3: Newman (Command Line)

```bash
# Install Newman if not already installed
npm install -g newman

# Run automation with Newman
newman run POSTMAN_FLOWS_CORRECTED.json --environment environment.json
```

## 📋 What the Automation Does

### ✅ Automatic Setup
- **Validates** your current setup
- **Creates environment** if needed
- **Builds 4 complete flows** automatically
- **Connects all requests** in proper sequence
- **Adds conditions** for smart branching

### 🎯 Created Flows
1. **Health Check Flow** - System verification
2. **IPFS Test Flow** - File operations
3. **Contract Interaction Flow** - Smart contract testing
4. **Market Monitoring Flow** - Market data tracking

### 🔧 Environment Variables Created
- `CONTRACT_ADDRESS` - Your deployed contract
- `RPC_URL` - Ethereum RPC endpoint
- `IPFS_API_URL` - IPFS node URL
- `OPENSEA_API_KEY` - OpenSea API key
- `ETHERSCAN_API_KEY` - Etherscan API key
- And more...

## 🛠️ Prerequisites

### Before Running Automation
1. **Import the collection**: `POSTMAN_FLOWS_CORRECTED.json`
2. **Have API keys ready**:
   - Etherscan API key
   - OpenSea API key (optional)
   - Infura/Alchemy project ID
3. **IPFS running** (for IPFS flow testing)

### API Keys Setup
```bash
# Get these keys:
Etherscan: https://etherscan.io/apis
OpenSea: https://docs.opensea.io/reference
Infura: https://infura.io/
```

## 🔍 Troubleshooting Automation

### Common Issues

#### "Collection not found"
**Solution**: Import `POSTMAN_FLOWS_CORRECTED.json` first

#### "Permission denied"
**Solution**: Ensure you're logged into Postman with appropriate permissions

#### "API key invalid"
**Solution**: Update environment variables with correct API keys

#### "IPFS not running"
**Solution**: Start IPFS daemon with `ipfs daemon`

### Debug Mode

Add this to the script for detailed logging:
```javascript
// Enable debug mode
const DEBUG = true;

// Add to console.log statements
if (DEBUG) {
    console.log('Debug: Your message here');
}
```

## 📱 Automation Features

### Smart Flow Creation
- **Auto-detects requests** in collection
- **Creates optimal connections** between requests
- **Adds conditional logic** for branching
- **Positions nodes** automatically for readability

### Environment Management
- **Creates environment** if missing
- **Sets up all required variables**
- **Provides descriptions** for each variable
- **Validates variable formats**

### Error Handling
- **Graceful failures** with helpful messages
- **Rollback capability** for partial failures
- **Detailed error reporting** for debugging
- **Recovery suggestions** for common issues

## 🎯 After Automation

### Test Your Flows

1. **Select Environment**: Choose "Lucky Cat Syndicate"
2. **Update Variables**: Add your actual API keys and addresses
3. **Run Health Check Flow**: Start with the simplest flow
4. **Check Results**: Verify all requests succeed

### Customize Flows

**Add delays**:
```javascript
// In flow connections, add delay nodes
{ delay: 3000 } // 3 second delay
```

**Add conditions**:
```javascript
// Conditional connections
{ condition: "contract_deployed == true" }
```

**Add error handling**:
```javascript
// Error branches
{ error: "handle_contract_error" }
```

## 🚀 Advanced Automation

### Custom Flow Definitions

Add your own flows to the automation script:

```javascript
const customFlow = {
    name: "My Custom Flow",
    description: "Custom workflow",
    requests: [
        "Request 1",
        "Request 2",
        "Request 3"
    ],
    conditions: [
        {
            from: "Request 2",
            to: "Error Handler",
            condition: "response_code != 200"
        }
    ]
};

// Add to flowDefinitions array
flowDefinitions.push(customFlow);
```

### Batch Operations

```javascript
// Create multiple flows at once
await Promise.all(
    flowDefinitions.map(flow => createSingleFlow(flow, requests, collection))
);
```

### Integration with CI/CD

```bash
# Add to your CI pipeline
- name: Setup Postman Flows
  run: |
    node postman_flow_automation.js
```

## 📊 Automation Results

### Expected Output
```
🐱 Lucky Cat Syndicate - Postman Flow Automation
==================================================
🔍 Validating setup...
✅ Collection exists
✅ Environment exists  
✅ Requests available
⚙️ Setting up environment...
✅ Created new environment: Lucky Cat Syndicate
🔧 Creating flow: Health Check Flow
✅ Created flow: Health Check Flow (ID: abc123)
🔧 Creating flow: IPFS Test Flow
✅ Created flow: IPFS Test Flow (ID: def456)
🔧 Creating flow: Contract Interaction Flow
✅ Created flow: Contract Interaction Flow (ID: ghi789)
🔧 Creating flow: Market Monitoring Flow
✅ Created flow: Market Monitoring Flow (ID: jkl012)
✅ All flows created successfully!
🎯 Flows created: Health Check Flow, IPFS Test Flow, Contract Interaction Flow, Market Monitoring Flow
==================================================
🎉 Automation completed successfully!
📝 Next steps:
   1. Update environment variables with your actual values
   2. Test the Health Check Flow first
   3. Customize flows as needed
```

## 🎉 Success Indicators

### ✅ Automation Successful
- All 4 flows created
- Environment set up
- No error messages
- Flows visible in Flow Builder

### ✅ Flows Working
- Health Check runs successfully
- IPFS operations work (if IPFS running)
- Contract queries respond (if deployed)
- Market data retrieved (if API keys valid)

---

**Your flows are now ready for automated creation! 🚀**

**Run the script and watch the magic happen! 🐱✨**
