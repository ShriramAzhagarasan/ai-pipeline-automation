# n8n_connector.py
import requests
import json
from typing import Dict, Any, Optional
import time

class N8NConnector:
    def __init__(self, webhook_url: str, timeout: int = 60):
        self.webhook_url = webhook_url
        self.timeout = timeout
    
    def execute_workflow(self, data: Dict[str, Any], wait_for_response: bool = True) -> Dict:
        """
        Execute N8N workflow via webhook
        
        Args:
            data: Data to send to the workflow
            wait_for_response: If True, wait for response. If False, fire-and-forget.
        
        Returns:
            Dict with success status and response data or error message
        """
        try:
            # Prepare request with proper headers
            headers = {
                'Content-Type': 'application/json',
                'Accept': 'application/json'
            }
            
            # Send request with timeout
            response = requests.post(
                self.webhook_url,
                json=data,
                headers=headers,
                timeout=self.timeout
            )
            
            # Handle different response scenarios
            if response.status_code == 200:
                # Try to parse JSON response
                try:
                    response_data = response.json() if response.text else {}
                except json.JSONDecodeError:
                    # If response is not JSON, treat as success with text response
                    response_data = {
                        'message': response.text if response.text else 'Workflow executed successfully',
                        'status_code': response.status_code
                    }
                
                return {
                    'success': True,
                    'data': response_data,
                    'execution_id': response.headers.get('x-execution-id') or 
                                   response.headers.get('X-Execution-Id') or
                                   response_data.get('execution_id', 'unknown'),
                    'status_code': response.status_code,
                    'raw_response': response.text[:500] if response.text else None
                }
            elif response.status_code == 202:
                # Accepted but processing asynchronously
                return {
                    'success': True,
                    'data': {
                        'message': 'Workflow accepted and processing',
                        'status': 'accepted'
                    },
                    'execution_id': response.headers.get('x-execution-id', 'unknown'),
                    'status_code': response.status_code,
                    'async': True
                }
            elif response.status_code == 404:
                # 404 - Webhook not registered (common in test mode)
                error_text = response.text[:500] if response.text else 'No error message'
                is_test_mode_error = 'not registered' in error_text.lower() or 'test mode' in error_text.lower()
                
                return {
                    'success': False,
                    'error': f'HTTP {response.status_code}: {error_text}',
                    'status_code': response.status_code,
                    'raw_response': error_text,
                    'webhook_not_registered': is_test_mode_error,
                    'test_mode_issue': is_test_mode_error
                }
            else:
                # Error response
                error_text = response.text[:500] if response.text else 'No error message'
                return {
                    'success': False,
                    'error': f'HTTP {response.status_code}: {error_text}',
                    'status_code': response.status_code,
                    'raw_response': error_text
                }
                
        except requests.exceptions.Timeout:
            # Timeout - workflow might still be processing
            return {
                'success': False,
                'error': f'Request timeout after {self.timeout}s - N8N workflow may still be processing. Check N8N execution logs.',
                'timeout': True,
                'suggestion': 'The workflow may have received the data but not responded. Check N8N for execution status.'
            }
        except requests.exceptions.ConnectionError as e:
            return {
                'success': False,
                'error': f'Could not connect to N8N at {self.webhook_url}',
                'connection_error': True,
                'details': str(e),
                'suggestion': 'Ensure N8N is running and the webhook URL is correct'
            }
        except requests.exceptions.RequestException as e:
            return {
                'success': False,
                'error': f'Request failed: {str(e)}',
                'details': str(e)
            }
        except Exception as e:
            return {
                'success': False,
                'error': f'Unexpected error: {str(e)}',
                'details': str(e)
            }
    
    def test_connection(self) -> Dict[str, Any]:
        """
        Test if the webhook URL is accessible
        
        Returns:
            Dict with connection status and details
        """
        try:
            # Try a simple POST request with test data
            test_data = {"test": True, "timestamp": time.time()}
            response = requests.post(
                self.webhook_url,
                json=test_data,
                headers={'Content-Type': 'application/json'},
                timeout=10
            )
            
            return {
                'connected': True,
                'status_code': response.status_code,
                'message': f'Webhook is reachable (HTTP {response.status_code})',
                'response_preview': response.text[:200] if response.text else 'No response body'
            }
        except requests.exceptions.Timeout:
            return {
                'connected': False,
                'error': 'Connection timeout - webhook may be slow or unresponsive'
            }
        except requests.exceptions.ConnectionError:
            return {
                'connected': False,
                'error': f'Cannot connect to {self.webhook_url} - check if N8N is running'
            }
        except Exception as e:
            return {
                'connected': False,
                'error': f'Connection test failed: {str(e)}'
            }
    
    def get_webhook_info(self) -> Dict[str, str]:
        """Get information about the webhook URL"""
        return {
            'url': self.webhook_url,
            'timeout': self.timeout,
            'method': 'POST'
        }