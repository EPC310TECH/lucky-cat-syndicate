/**
 * Lucky Cat Syndicate - Postman Flow Automation Script
 * 
 * This script automates the creation of Postman flows for the NFT project.
 * Run this in Postman's console (Ctrl+Alt+C) or in the Postman Sandbox.
 */

// Flow definitions for Lucky Cat Syndicate
const flowDefinitions = [
    {
        name: "Health Check Flow",
        description: "Verify all systems are working",
        requests: [
            "Start Health Check",
            "Get ETH Price", 
            "Get Gas Price",
            "Check Contract Status"
        ],
        conditions: [
            {
                from: "Check Contract Status",
                to: "End",
                condition: "contract_deployed == true"
            }
        ]
    },
    {
        name: "IPFS Test Flow", 
        description: "Test IPFS upload and retrieval",
        requests: [
            "Check IPFS Status",
            "Upload Test File",
            "Retrieve Uploaded File"
        ],
        conditions: [
            {
                from: "Check IPFS Status", 
                to: "Upload Test File",
                condition: "ipfs_running == true"
            }
        ]
    },
    {
        name: "Contract Interaction Flow",
        description: "Test smart contract operations", 
        reques ts: [
            "Get Collection Info",
            "Get Total Supply", 
            "Get Mint Price"
        ]
    },
    {
        name: "Market Monitoring Flow",
        description: "Monitor market data",
        requests: [
            "Get OpenSea Stats",
            "Get Market ETH Price"
        ]
    }
];

// Main automation function
async function createFlowsAutomatically() {
    console.log('🚀 Starting Lucky Cat Syndicate Flow Automation...');
    
    try {
        // Get current workspace
        const workspace = await pm.workspace.get();
        console.log('📁 Workspace:', workspace.name);
        
        // Get collections
        const collections = await pm.collection.getAll();
        const targetCollection = collections.find(c => c.name.includes('Lucky Cat Syndicate'));
        
        if (!targetCollection) {
            throw new Error('Lucky Cat Syndicate collection not found. Please import the collection first.');
        }
        
        console.log('📋 Found collection:', targetCollection.name);
        
        // Get all requests from collection
        const requests = await pm.request.getAll({
            collection: targetCollection.id
        });
        
        console.log(`📄 Found ${requests.length} requests in collection`);
        
        // Create each flow
        for (const flowDef of flowDefinitions) {
            await createSingleFlow(flowDef, requests, targetCollection);
        }
        
        console.log('✅ All flows created successfully!');
        console.log('🎯 Flows created:', flowDefinitions.map(f => f.name).join(', '));
        
    } catch (error) {
        console.error('❌ Error creating flows:', error.message);
        console.log('💡 Make sure:');
        console.log('   1. Lucky Cat Syndicate collection is imported');
        console.log('   2. Environment variables are set');
        console.log('   3. You have permission to create flows');
    }
}

// Create individual flow
async function createSingleFlow(flowDef, allRequests, collection) {
    console.log(`🔧 Creating flow: ${flowDef.name}`);
    
    try {
        // Find request IDs for this flow
        const flowRequests = [];
        for (const requestName of flowDef.requests) {
            const request = allRequests.find(r => r.name === requestName);
            if (request) {
                flowRequests.push({
                    id: request.id,
                    name: request.name
                });
            } else {
                console.warn(`⚠️ Request not found: ${requestName}`);
            }
        }
        
        if (flowRequests.length === 0) {
            throw new Error(`No valid requests found for flow: ${flowDef.name}`);
        }
        
        // Create flow object
        const flow = {
            name: flowDef.name,
            description: flowDef.description,
            workspace: collection.workspace,
            collection: collection.id,
            definition: {
                nodes: createFlowNodes(flowRequests),
                connections: createFlowConnections(flowRequests, flowDef.conditions || [])
            }
        };
        
        // Create the flow using Postman API
        const createdFlow = await pm.flow.create(flow);
        console.log(`✅ Created flow: ${createdFlow.name} (ID: ${createdFlow.id})`);
        
        return createdFlow;
        
    } catch (error) {
        console.error(`❌ Failed to create flow ${flowDef.name}:`, error.message);
        throw error;
    }
}

// Create flow nodes
function createFlowNodes(requests) {
    const nodes = [];
    
    // Add Start node
    nodes.push({
        id: 'start',
        type: 'start',
        position: { x: 100, y: 100 },
        data: { label: 'Start' }
    });
    
    // Add request nodes
    requests.forEach((request, index) => {
        nodes.push({
            id: request.id,
            type: 'request',
            position: { x: 100 + (index * 200), y: 100 },
            data: { 
                label: request.name,
                requestId: request.id,
                requestName: request.name
            }
        });
    });
    
    // Add End node
    nodes.push({
        id: 'end',
        type: 'end', 
        position: { x: 100 + (requests.length * 200), y: 100 },
        data: { label: 'End' }
    });
    
    return nodes;
}

// Create flow connections
function createFlowConnections(requests, conditions) {
    const connections = [];
    
    // Connect Start to first request
    if (requests.length > 0) {
        connections.push({
            source: 'start',
            target: requests[0].id,
            sourceHandle: 'source',
            targetHandle: 'target'
        });
    }
    
    // Connect requests sequentially
    for (let i = 0; i < requests.length - 1; i++) {
        connections.push({
            source: requests[i].id,
            target: requests[i + 1].id,
            sourceHandle: 'source',
            targetHandle: 'target'
        });
    }
    
    // Connect last request to End
    if (requests.length > 0) {
        connections.push({
            source: requests[requests.length - 1].id,
            target: 'end',
            sourceHandle: 'source',
            targetHandle: 'target'
        });
    }
    
    // Add conditional connections
    conditions.forEach(condition => {
        const sourceRequest = requests.find(r => r.name === condition.from);
        if (sourceRequest) {
            connections.push({
                source: sourceRequest.id,
                target: condition.to,
                sourceHandle: 'source',
                targetHandle: 'target',
                condition: condition.condition
            });
        }
    });
    
    return connections;
}

// Environment setup helper
async function setupEnvironment() {
    console.log('⚙️ Setting up environment...');
    
    const envVars = [
        { key: 'CONTRACT_ADDRESS', value: '0x...', description: 'Deployed smart contract address' },
        { key: 'RPC_URL', value: 'https://sepolia.infura.io/v3/YOUR_PROJECT_ID', description: 'Ethereum RPC endpoint' },
        { key: 'IPFS_API_URL', value: 'http://localhost:5001', description: 'IPFS API endpoint' },
        { key: 'IPFS_GATEWAY_URL', value: 'https://ipfs.io', description: 'IPFS gateway' },
        { key: 'OPENSEA_API_KEY', value: 'YOUR_OPENSEA_API_KEY', description: 'OpenSea API key' },
        { key: 'ETHERSCAN_API_KEY', value: 'YOUR_ETHERSCAN_API_KEY', description: 'Etherscan API key' },
        { key: 'COLLECTION_SLUG', value: 'lucky-cat-syndicate', description: 'OpenSea collection slug' },
        { key: 'TOKEN_ID', value: '1', description: 'Token ID for testing' },
        { key: 'WALLET_ADDRESS', value: '0x...', description: 'Your wallet address' }
    ];
    
    try {
        // Check if environment already exists
        const environments = await pm.environment.getAll();
        let targetEnv = environments.find(e => e.name === 'Lucky Cat Syndicate');
        
        if (!targetEnv) {
            // Create new environment
            targetEnv = await pm.environment.create({
                name: 'Lucky Cat Syndicate',
                values: envVars
            });
            console.log('✅ Created new environment: Lucky Cat Syndicate');
        } else {
            console.log('ℹ️ Environment already exists: Lucky Cat Syndicate');
        }
        
        return targetEnv;
        
    } catch (error) {
        console.error('❌ Error setting up environment:', error.message);
        throw error;
    }
}

// Validation helper
async function validateSetup() {
    console.log('🔍 Validating setup...');
    
    const checks = [
        {
            name: 'Collection exists',
            check: async () => {
                const collections = await pm.collection.getAll();
                return collections.some(c => c.name.includes('Lucky Cat Syndicate'));
            }
        },
        {
            name: 'Environment exists', 
            check: async () => {
                const environments = await pm.environment.getAll();
                return environments.some(e => e.name === 'Lucky Cat Syndicate');
            }
        },
        {
            name: 'Requests available',
            check: async () => {
                const collections = await pm.collection.getAll();
                const targetCollection = collections.find(c => c.name.includes('Lucky Cat Syndicate'));
                if (!targetCollection) return false;
                
                const requests = await pm.request.getAll({
                    collection: targetCollection.id
                });
                return requests.length > 0;
            }
        }
    ];
    
    let allValid = true;
    
    for (const check of checks) {
        try {
            const result = await check.check();
            console.log(`${result ? '✅' : '❌'} ${check.name}`);
            if (!result) allValid = false;
        } catch (error) {
            console.log(`❌ ${check.name} (Error: ${error.message})`);
            allValid = false;
        }
    }
    
    return allValid;
}

// Main execution function
async function runAutomation() {
    console.log('🐱 Lucky Cat Syndicate - Postman Flow Automation');
    console.log('=' .repeat(50));
    
    try {
        // Validate setup first
        const isValid = await validateSetup();
        if (!isValid) {
            console.log('❌ Setup validation failed. Please import the collection and set up environment first.');
            return;
        }
        
        // Setup environment if needed
        await setupEnvironment();
        
        // Create flows
        await createFlowsAutomatically();
        
        console.log('=' .repeat(50));
        console.log('🎉 Automation completed successfully!');
        console.log('📝 Next steps:');
        console.log('   1. Update environment variables with your actual values');
        console.log('   2. Test the Health Check Flow first');
        console.log('   3. Customize flows as needed');
        
    } catch (error) {
        console.error('💥 Automation failed:', error.message);
        console.log('🔧 Manual setup instructions are available in POSTMAN_FLOW_INSTRUCTIONS.md');
    }
}

// Export for use in different contexts
if (typeof module !== 'undefined' && module.exports) {
    module.exports = {
        runAutomation,
        createFlowsAutomatically,
        setupEnvironment,
        validateSetup
    };
}

// Auto-run if in Postman context
if (typeof pm !== 'undefined') {
    // Run the automation
    runAutomation();
} else {
    console.log('⚠️ This script must be run in Postman context');
    console.log('📝 Copy this script and run it in Postman console (Ctrl+Alt+C)');
}
