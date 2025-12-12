#!/usr/bin/env python3
"""
Test script for N8N webhook connection
Run this to verify your webhook is working correctly
"""

import requests
import json
import sys
from datetime import datetime

# Default webhook URL - change if needed
WEBHOOK_URL = "http://localhost:5678/webhook-test/madison-pipeline"

def test_webhook():
    """Test the N8N webhook with sample data"""
    
    print("🔍 Testing N8N Webhook Connection")
    print("=" * 50)
    print(f"Webhook URL: {WEBHOOK_URL}\n")
    
    # Test data
    test_data = {
        "company": "Test Corp",
        "email": "test@example.com",
        "value": 10000,
        "industry": "Technology",
        "workflow": "Lead Enrichment → HubSpot → Notion",
        "timestamp": datetime.now().isoformat()
    }
    
    print("📤 Sending test data:")
    print(json.dumps(test_data, indent=2))
    print("\n" + "-" * 50 + "\n")
    
    try:
        # Send request
        print("⏳ Sending request...")
        response = requests.post(
            WEBHOOK_URL,
            json=test_data,
            headers={'Content-Type': 'application/json'},
            timeout=30
        )
        
        print(f"✅ Response received!")
        print(f"   Status Code: {response.status_code}")
        print(f"   Headers: {dict(response.headers)}\n")
        
        # Parse response
        if response.text:
            try:
                response_json = response.json()
                print("📋 Response JSON:")
                print(json.dumps(response_json, indent=2))
            except json.JSONDecodeError:
                print("📋 Response Text:")
                print(response.text)
        else:
            print("⚠️  No response body received")
        
        # Check status
        if response.status_code == 200:
            print("\n✅ SUCCESS: Webhook is working correctly!")
            return True
        elif response.status_code == 202:
            print("\n⚠️  ACCEPTED: Request accepted but processing asynchronously")
            return True
        else:
            print(f"\n❌ ERROR: Received status code {response.status_code}")
            return False
            
    except requests.exceptions.Timeout:
        print("\n❌ TIMEOUT: Request timed out after 30 seconds")
        print("   This usually means:")
        print("   - N8N received the data but didn't respond")
        print("   - Workflow is missing 'Respond to Webhook' node")
        print("   - Workflow is taking too long to process")
        return False
        
    except requests.exceptions.ConnectionError:
        print("\n❌ CONNECTION ERROR: Could not connect to N8N")
        print("   Check:")
        print("   - Is N8N running on localhost:5678?")
        print("   - Is the webhook URL correct?")
        print("   - Is the workflow active?")
        return False
        
    except Exception as e:
        print(f"\n❌ ERROR: {str(e)}")
        return False

if __name__ == "__main__":
    # Allow custom URL as command line argument
    if len(sys.argv) > 1:
        WEBHOOK_URL = sys.argv[1]
    
    success = test_webhook()
    sys.exit(0 if success else 1)

