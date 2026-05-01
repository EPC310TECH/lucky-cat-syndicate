# Postman Flow Builder Instructions

Since the flow format needs to be created manually in Postman's Flow Builder, here are the step-by-step instructions to create the flows using the corrected collection.

## 🚀 Step-by-Step Flow Creation

### Step 1: Import the Corrected Collection
1. **Import** `POSTMAN_FLOWS_CORRECTED.json` into Postman
2. **Set up environment** with your API keys and addresses
3. **Test individual requests** to ensure they work

### Step 2: Create Health Check Flow

1. **Click "Flows"** in the left sidebar
2. **Click "Create Flow"**
3. **Name it**: "Health Check Flow"

4. **Add these blocks in order**:
   ```
   Start → Get ETH Price → Get Gas Price → Check Contract Status → End
   ```

5. **Connect the blocks**:
   - Drag from **Start** to **Get ETH Price**
   - Drag from **Get ETH Price** to **Get Gas Price**   - Drag from **Get Gas Price** to **Check Contract Status**
   - Drag from **Check Contract Status** to **End**

### Step 3: Create IPFS Flow

1. **Create new flow**: "IPFS Test Flow"
2. **Add blocks**:
   ```
   Start → Check IPFS Status → Upload Test File → Retrieve Uploaded File → End
   ```

3. **Connect blocks** in sequence

### Step 4: Create Contract Flow

1. **Create new flow**: "Contract Interaction Flow"
2. **Add blocks**:
   ```
   Start → Get Collection Info → Get Total Supply → Get Mint Price → End
   ```

3. **Connect blocks** in sequence

### Step 5: Create Market Flow

1. **Create new flow**: "Market Monitoring Flow"
2. **Add blocks**:
   ```
   Start → Get OpenSea Stats → Get Market ETH Price → End
   ```

3. **Connect blocks** in sequence

## 🔧 Flow Configuration

### Add Conditions (Optional)

For the **Health Check Flow**, add conditions:

1. **Right-click connection** → "Add condition"
2. **Add condition for contract status**:
   ```
   If contract_deployed == true
   Then: Continue to End
   Else: Add error block
   ```

### Add Delays (For Transactions)

For flows that need delays:

1. **Add "Delay" block** between requests
2. **Set delay time**: 3-5 seconds
3. **Use for**: IPFS operations, transaction confirmations

### Add Error Handling

1. **Add "If/Else" block** after critical requests
2. **Set condition**: `pm.response.code != 200`
3. **Add error logging** in the false branch

## 🎯 Running the Flows

### Test Health Check Flow First

1. **Select your environment** ("Lucky Cat Syndicate")
2. **Open "Health Check Flow"**
3. **Click "Run"**
4. **Watch the progress** in real-time
5. **Check console output** for results

### Expected Results

**Health Check Flow should show**:
- ✅ ETH Price: $[current price]
- ✅ Gas Price: [current Gwei]
- ✅ Contract Status: Deployed or Not Deployed

**IPFS Flow should show**:
- ✅ IPFS Status: Running
- ✅ File Upload: CID generated
- ✅ File Retrieval: Success

## 🛠️ Troubleshooting Flows

### Common Issues

**Flow won't start**:
- Check environment is selected
- Verify all required variables are set
- Ensure requests are properly connected

**Request fails in flow**:
- Check individual request works in collection
- Verify environment variables are correct
- Check API keys and network access

**Flow stops unexpectedly**:
- Check for missing connections
- Verify all blocks are properly linked
- Look for error conditions stopping flow

### Debug Tips

**Enable console logging**:
```javascript
// Add to request test scripts
console.log('Flow step: ' + pm.info.requestName);
console.log('Response code: ' + pm.response.code);
```

**Check environment variables**:
```javascript
// Add to flow start
console.log('Contract Address: ' + pm.environment.get('CONTRACT_ADDRESS'));
console.log('RPC URL: ' + pm.environment.get('RPC_URL'));
```

## 📱 Flow Best Practices

### Organization
- **Use descriptive names** for flows
- **Group related flows** together
- **Add descriptions** for complex logic
- **Use colors** to distinguish flow types

### Performance
- **Minimize delays** where possible
- **Use parallel requests** when appropriate
- **Cache responses** for repeated calls
- **Monitor execution time**

### Error Handling
- **Add conditions** for critical paths
- **Log errors** for debugging
- **Provide fallback** options
- **Handle timeouts** gracefully

## 🚀 Advanced Flow Features

### Data Passing Between Requests
```javascript
// In request test script
pm.environment.set('next_request_data', response.data.value);
```

### Conditional Logic
```javascript
// In flow condition
pm.environment.get('contract_deployed') === true
```

### Dynamic Values
```javascript
// Use environment variables in request URLs
{{CONTRACT_ADDRESS}}
{{TOKEN_ID}}
{{UPLOADED_CID}}
```

---

**Your flows are now ready to create and test! 🐱✨**

**Start with the Health Check Flow to verify everything is working correctly.**
