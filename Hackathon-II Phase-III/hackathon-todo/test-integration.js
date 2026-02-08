/**
 * Basic integration test to verify frontend-backend connectivity
 */

const axios = require('axios');

async function testApiConnection() {
  const BACKEND_URL = process.env.BACKEND_URL || 'http://localhost:8000';

  console.log('Testing API connection...');

  try {
    // Test health endpoint
    const healthResponse = await axios.get(`${BACKEND_URL}/health`);
    console.log('✓ Health check passed:', healthResponse.data);

    // Test root endpoint
    const rootResponse = await axios.get(`${BACKEND_URL}/`);
    console.log('✓ Root endpoint accessible:', rootResponse.data);

    console.log('\nIntegration test completed successfully!');
    console.log('Backend is accessible at:', BACKEND_URL);

  } catch (error) {
    console.error('✗ Integration test failed:');
    console.error(error.message);
    if (error.response) {
      console.error('Response status:', error.response.status);
      console.error('Response data:', error.response.data);
    }
    process.exit(1);
  }
}

// Run the test
testApiConnection();