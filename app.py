# app.py - Fixed UI with Proper Colors
import streamlit as st
import requests
import pandas as pd
import plotly.graph_objects as go
from datetime import datetime
import json
import time
from n8n_connector import N8NConnector

# Page config
st.set_page_config(
    page_title="AI Pipeline Automation Tool",
    page_icon="🚀",
    layout="wide"
)

# Fix the visibility issue with proper dark theme
st.markdown("""
<style>
    /* Dark background for main app */
    .stApp {
        background: linear-gradient(135deg, #1e3c72 0%, #2a5298 100%);
    }
    
    /* Make all text visible */
    .stMarkdown, .stText, label, .stCaption {
        color: white !important;
    }
    
    /* Style input fields for visibility */
    .stTextInput > div > div > input,
    .stNumberInput > div > div > input,
    .stSelectbox > div > div > select {
        background-color: rgba(255, 255, 255, 0.1);
        border: 1px solid rgba(255, 255, 255, 0.3);
        color: white !important;
        border-radius: 5px;
    }
    
    /* Style buttons for visibility */
    .stButton > button {
        background: linear-gradient(90deg, #00d4aa 0%, #0071e3 100%);
        color: white;
        border: none;
        border-radius: 8px;
        padding: 0.75rem 1.5rem;
        font-weight: 600;
        box-shadow: 0 4px 15px rgba(0, 212, 170, 0.3);
    }
    
    .stButton > button:hover {
        box-shadow: 0 6px 20px rgba(0, 212, 170, 0.5);
        transform: translateY(-2px);
    }
    
    /* Fix tab visibility */
    .stTabs [data-baseweb="tab-list"] {
        background-color: rgba(255, 255, 255, 0.1);
        border-radius: 10px;
        padding: 5px;
    }
    
    .stTabs [data-baseweb="tab"] {
        color: white !important;
        background-color: transparent;
    }
    
    .stTabs [aria-selected="true"] {
        background-color: rgba(0, 212, 170, 0.3) !important;
    }
    
    /* Fix radio buttons */
    .stRadio > label {
        color: white !important;
    }
    
    /* Fix selectbox text */
    .stSelectbox label {
        color: white !important;
    }
    
    /* Fix metrics */
    [data-testid="metric-container"] {
        background-color: rgba(255, 255, 255, 0.1);
        border: 1px solid rgba(255, 255, 255, 0.2);
        padding: 15px;
        border-radius: 10px;
        backdrop-filter: blur(10px);
    }
    
    [data-testid="metric-container"] label {
        color: white !important;
    }
    
    /* Fix expander */
    .streamlit-expanderHeader {
        background-color: rgba(255, 255, 255, 0.1);
        color: white !important;
        border-radius: 5px;
    }
    
    /* Fix sidebar */
    section[data-testid="stSidebar"] {
        background: linear-gradient(180deg, #1a1a2e 0%, #16213e 100%);
    }
    
    section[data-testid="stSidebar"] .stMarkdown {
        color: white !important;
    }
    
    /* Fix alerts and success messages */
    .stAlert {
        background-color: rgba(255, 255, 255, 0.1);
        border: 1px solid rgba(255, 255, 255, 0.3);
        color: white;
    }
    
    /* Headers */
    h1, h2, h3 {
        color: white !important;
    }
    
    /* Dividers */
    hr {
        border-color: rgba(255, 255, 255, 0.2);
    }
</style>
""", unsafe_allow_html=True)

# Sidebar with dark theme
with st.sidebar:
    st.title("⚙️ Configuration")
    
    webhook_url = st.text_input(
        "N8N Webhook URL",
        value="http://localhost:5678/webhook-test/madison-pipeline",
        help="Enter your N8N webhook endpoint"
    )
    
    # Show mode indicator
    if "/webhook-test/" in webhook_url:
        st.warning("⚠️ **Test Mode**: Click 'Execute workflow' in N8N before each use")
        if st.button("🔄 Switch to Production URL", use_container_width=True):
            new_url = webhook_url.replace("/webhook-test/", "/webhook/")
            st.info(f"💡 Change URL to: `{new_url}`")
    elif "/webhook/" in webhook_url:
        st.success("✅ **Production Mode**: Webhook stays active")
    
    st.divider()
    
    st.subheader("📊 Workflow Stats")
    col1, col2 = st.columns(2)
    with col1:
        st.metric("Active", "12", "+3")
    with col2:
        st.metric("Today", "47", "+15")
    
    st.metric("Success Rate", "98.5%", "+2.1%")
    
    st.divider()
    
    if st.button("🔗 Test N8N Connection", use_container_width=True):
        with st.spinner("Testing connection..."):
            connector = N8NConnector(webhook_url, timeout=10)
            result = connector.test_connection()
            
            if result.get('connected'):
                st.success(f"✅ {result.get('message', 'Connected successfully!')}")
                if result.get('response_preview'):
                    with st.expander("📋 Response Preview"):
                        st.text(result['response_preview'])
            else:
                st.error(f"❌ {result.get('error', 'Connection failed')}")
                if result.get('suggestion'):
                    st.info(f"💡 {result.get('suggestion')}")

# Main header
st.markdown("""
<h1 style='text-align: center; color: white; font-size: 3em;'>
    🚀 AI Pipeline Automation Tool
</h1>
<p style='text-align: center; color: rgba(255,255,255,0.8); font-size: 1.2em;'>
    Transform Your Workflow in Minutes, Not Hours
</p>
<p style='text-align: center; color: rgba(255,255,255,0.6);'>
    By Shriram Azhagarasan • AI-to-Production Pipeline Specialist
</p>
""", unsafe_allow_html=True)

# Main tabs
tab1, tab2, tab3, tab4 = st.tabs(["🚀 Execute", "📊 Analytics", "📚 Documentation", "⚙️ Settings"])

with tab1:
    col1, col2 = st.columns(2, gap="large")
    
    with col1:
        st.markdown("### 📥 Input Data")
        
        input_method = st.radio(
            "Select Input Method",
            ["Manual Entry", "CSV Upload", "API Connection"],
            horizontal=True
        )
        
        if input_method == "Manual Entry":
            company_name = st.text_input("Company Name", placeholder="e.g., Tech Corp")
            contact_email = st.text_input("Contact Email", placeholder="e.g., contact@techcorp.com")
            deal_value = st.number_input("Deal Value ($)", min_value=0, value=10000, step=1000)
            industry = st.selectbox(
                "Industry",
                ["Technology", "Healthcare", "Finance", "Retail", "Manufacturing", "Other"]
            )
        
        elif input_method == "CSV Upload":
            uploaded_file = st.file_uploader("Choose a CSV file", type=['csv'])
            if uploaded_file:
                df = pd.read_csv(uploaded_file)
                st.success(f"✅ Loaded {len(df)} records")
                with st.expander("Preview Data"):
                    st.dataframe(df.head())
        
        else:  # API Connection
            api_endpoint = st.text_input("API Endpoint", placeholder="https://api.example.com/data")
            api_key = st.text_input("API Key", type="password", placeholder="Your API key")
    
    with col2:
        st.markdown("### 🎯 Workflow Configuration")
        
        workflow_type = st.selectbox(
            "Select Workflow",
            [
                "Lead Enrichment → HubSpot → Notion",
                "Data Processing → Export",
                "Full Automation Pipeline",
                "Custom N8N Workflow"
            ]
        )
        
        st.info("This workflow will process your data through the selected pipeline")
        
        with st.expander("⚡ Advanced Settings"):
            col_a, col_b = st.columns(2)
            with col_a:
                parallel_processing = st.checkbox("Parallel Processing", value=True)
                retry_on_failure = st.checkbox("Auto-Retry on Failure", value=True)
                wait_for_response = st.checkbox("Wait for Response", value=True, 
                                                help="If unchecked, fire-and-forget mode")
            with col_b:
                max_retries = st.number_input("Max Retries", 1, 5, 3)
                timeout = st.slider("Timeout (seconds)", 30, 300, 60)
    
    st.divider()
    
    # Execute button - centered
    col1, col2, col3 = st.columns([1, 2, 1])
    with col2:
        if st.button("🚀 Execute Workflow", use_container_width=True, type="primary"):
            if input_method == "Manual Entry" and (not company_name or not contact_email):
                st.error("⚠️ Please fill in all required fields")
            else:
                # Progress tracking
                progress = st.progress(0)
                status = st.empty()
                
                # Prepare data
                workflow_data = {
                    "company": company_name if 'company_name' in locals() else "",
                    "email": contact_email if 'contact_email' in locals() else "",
                    "value": deal_value if 'deal_value' in locals() else 0,
                    "industry": industry if 'industry' in locals() else "Technology",
                    "workflow": workflow_type,
                    "timestamp": datetime.now().isoformat()
                }
                
                try:
                    # Initialize connector
                    connector = N8NConnector(webhook_url, timeout=timeout if 'timeout' in locals() else 60)
                    
                    # Execution steps
                    status.text("🔄 Initializing workflow...")
                    progress.progress(20)
                    time.sleep(0.5)
                    
                    status.text("📤 Sending data to N8N...")
                    progress.progress(40)
                    
                    # Execute workflow
                    start_time = time.time()
                    result = connector.execute_workflow(
                        workflow_data, 
                        wait_for_response=wait_for_response if 'wait_for_response' in locals() else True
                    )
                    execution_time = time.time() - start_time
                    
                    status.text("⚙️ Processing workflow...")
                    progress.progress(70)
                    time.sleep(0.5)
                    
                    # Handle result
                    if result.get('success'):
                        progress.progress(100)
                        status.text("✅ Workflow completed!")
                        
                        st.balloons()
                        st.success("🎉 Workflow executed successfully!")
                        
                        # Display metrics
                        col1, col2, col3, col4 = st.columns(4)
                        with col1:
                            st.metric("Status", "Success", "✓")
                        with col2:
                            st.metric("Duration", f"{execution_time:.2f}s", f"-{max(0, 2.3-execution_time):.2f}s")
                        with col3:
                            st.metric("Records", "1", "+1")
                        with col4:
                            st.metric("Cost", "$0.02", "-$0.01")
                        
                        # Show response data
                        response_data = result.get('data', {})
                        if response_data:
                            with st.expander("📋 View Response Data"):
                                st.json(response_data)
                        
                        # Show execution ID if available
                        exec_id = result.get('execution_id')
                        if exec_id and exec_id != 'unknown':
                            st.info(f"📝 Execution ID: `{exec_id}`")
                        
                        # Show raw response for debugging
                        if result.get('raw_response'):
                            with st.expander("🔍 Debug: Raw Response"):
                                st.text(result['raw_response'])
                    else:
                        progress.progress(100)
                        status.text("❌ Workflow failed")
                        
                        # Handle different error types
                        error_msg = result.get('error', 'Unknown error')
                        st.error(f"❌ {error_msg}")
                        
                        # Provide helpful suggestions based on error type
                        if result.get('test_mode_issue') or result.get('webhook_not_registered'):
                            st.warning("🚨 **Webhook Not Registered (Test Mode Issue)**")
                            st.error("""
                            **The Problem:**
                            N8N is in **test mode** and the webhook is not activated. In test mode, 
                            webhooks must be activated manually before they can receive requests.
                            
                            **How to Fix:**
                            
                            **Option 1: Activate Webhook in N8N (Quick Fix)**
                            1. Go to your N8N workflow canvas
                            2. Click the **"Execute workflow"** button (play button) on the canvas
                            3. This activates the webhook for ONE call
                            4. Immediately try your request again from Streamlit
                            
                            **Option 2: Switch to Production Mode (Recommended)**
                            1. In N8N webhook node, click on **"Production URL"** tab
                            2. Copy the production webhook URL
                            3. Update the webhook URL in the sidebar (replace `/webhook-test/` with `/webhook/`)
                            4. Production webhooks stay active and don't need manual activation
                            
                            **Option 3: Activate Workflow Permanently**
                            1. In N8N, click the workflow settings
                            2. Set workflow to **"Active"** mode
                            3. This keeps the webhook registered permanently
                            
                            **Current Error Details:**
                            The webhook path exists but isn't registered because N8N test mode requires 
                            manual activation before each use.
                            """)
                        elif result.get('timeout'):
                            st.warning("⏱️ **Timeout Issue Detected**")
                            st.info("""
                            **Possible causes:**
                            - N8N workflow is processing but not configured to respond
                            - Workflow has a "Respond to Webhook" node that's not properly connected
                            - Workflow execution is taking longer than expected
                            
                            **Solutions:**
                            1. Check N8N execution logs to see if workflow received the data
                            2. Ensure "Respond to Webhook" node is properly configured in N8N
                            3. Set "Respond" mode to "Immediately" in webhook node settings
                            4. Add a "Respond to Webhook" node at the end of your workflow
                            5. Increase timeout in Advanced Settings
                            """)
                        elif result.get('connection_error'):
                            st.warning("🔌 **Connection Issue**")
                            st.info("""
                            **Check:**
                            - Is N8N running on `localhost:5678`?
                            - Is the webhook URL correct?
                            - Is the workflow active in N8N?
                            """)
                        elif result.get('status_code') == 404:
                            st.warning("🔍 **404 Not Found**")
                            st.info("""
                            **Possible causes:**
                            - Webhook path doesn't match N8N configuration
                            - Webhook is not registered (test mode issue)
                            - Workflow is not active
                            
                            **Solutions:**
                            1. Verify the webhook path in N8N matches your URL
                            2. Click "Execute workflow" in N8N to activate test webhook
                            3. Or switch to production webhook URL
                            4. Check that workflow is set to "Active" in N8N
                            """)
                        
                        # Show debug info
                        with st.expander("🔍 Debug Information"):
                            st.json(result)
                        
                except Exception as e:
                    progress.progress(100)
                    status.text("❌ Unexpected error")
                    st.error(f"❌ Error: {str(e)}")
                    st.info("💡 Make sure N8N is running and the workflow is active")
                    
                    # Show full error for debugging
                    with st.expander("🔍 Full Error Details"):
                        import traceback
                        st.code(traceback.format_exc())

with tab2:
    st.markdown("### 📊 Performance Analytics")
    
    # KPI Metrics
    col1, col2, col3, col4 = st.columns(4)
    with col1:
        st.metric("Total Executions", "3,847", "↑ 12%")
    with col2:
        st.metric("Avg Duration", "2.3 sec", "↓ 18%")
    with col3:
        st.metric("Success Rate", "98.5%", "↑ 2.1%")
    with col4:
        st.metric("Cost Saved", "$12,450", "↑ 34%")
    
    # Chart
    dates = pd.date_range(start='2024-11-01', end='2024-11-21', freq='D')
    values = [45 + i*2 + (i%3)*5 for i in range(len(dates))]
    
    fig = go.Figure()
    fig.add_trace(go.Scatter(
        x=dates,
        y=values,
        mode='lines',
        fill='tozeroy',
        line=dict(color='#00d4aa', width=2),
        fillcolor='rgba(0, 212, 170, 0.2)'
    ))
    fig.update_layout(
        title="Daily Workflow Executions",
        title_font_color="white",
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(255,255,255,0.1)",
        font=dict(color="white"),
        height=400,
        showlegend=False,
        xaxis=dict(gridcolor="rgba(255,255,255,0.1)"),
        yaxis=dict(gridcolor="rgba(255,255,255,0.1)")
    )
    st.plotly_chart(fig, use_container_width=True)

with tab3:
    st.markdown("### 📚 Documentation")
    
    doc_tabs = st.tabs(["Quick Start", "N8N Setup", "Troubleshooting", "API Reference"])
    
    with doc_tabs[0]:
        st.markdown("""
        #### Quick Start Guide
        1. **Configure N8N**: Add webhook to your workflow
        2. **Enter Data**: Fill in company information
        3. **Select Workflow**: Choose processing pipeline
        4. **Execute**: Click the button and monitor progress
        
        #### Test Data
        - **Company**: Tech Corp
        - **Email**: demo@techcorp.com
        - **Value**: $10,000
        - **Industry**: Technology
        """)
    
    with doc_tabs[1]:
        st.markdown("""
        #### N8N Webhook Configuration
        
        **Critical: Fixing "Unused Respond to Webhook" Error**
        
        If you're getting timeout errors, follow these steps:
        
        1. **Add Respond to Webhook Node**
           - Add a "Respond to Webhook" node at the END of your workflow
           - Connect it to your last processing node
        
        2. **Configure Webhook Node**
           - In your Webhook trigger node, set:
             - **Respond**: "Immediately" or "When Last Node Finishes"
             - **Response Code**: 200
             - **Response Data**: "First Entry JSON" or "All Entries"
        
        3. **Configure Respond Node**
           - Set **Response Code**: 200
           - Set **Response Data**: JSON with your workflow results
           - Example response:
             ```json
             {
               "success": true,
               "execution_id": "{{ $execution.id }}",
               "data": {
                 "company": "{{ $json.company }}",
                 "processed": true
               }
             }
             ```
        
        4. **Test Your Workflow**
           - Use the "Test N8N Connection" button in the sidebar
           - Check N8N execution logs for errors
        
        #### Webhook URL Format
        
        **Test Mode (requires activation):**
        ```
        http://localhost:5678/webhook-test/madison-pipeline
        ```
        ⚠️ **Important**: Test webhooks must be activated by clicking "Execute workflow" in N8N before use!
        
        **Production Mode (always active):**
        ```
        http://localhost:5678/webhook/madison-pipeline
        ```
        ✅ Production webhooks stay active and don't need manual activation.
        
        **How to Switch:**
        - In N8N webhook node, click "Production URL" tab
        - Copy the production URL
        - Update the URL in Streamlit sidebar
        - Replace `/webhook-test/` with `/webhook/` in the URL
        """)
    
    with doc_tabs[2]:
        st.markdown("""
        #### Common Issues & Solutions
        
        **❌ Timeout Error**
        - **Cause**: N8N workflow not configured to respond
        - **Solution**: Add "Respond to Webhook" node (see N8N Setup tab)
        - **Workaround**: Increase timeout in Advanced Settings
        
        **❌ Connection Error**
        - **Cause**: N8N not running or wrong URL
        - **Solution**: 
          - Verify N8N is running: `http://localhost:5678`
          - Check webhook URL in sidebar
          - Ensure workflow is active
        
        **❌ HTTP 404: "Webhook Not Registered"**
        - **Cause**: N8N test mode requires manual webhook activation
        - **Solution**:
          - **Quick Fix**: Click "Execute workflow" button in N8N canvas, then retry
          - **Better Fix**: Switch to Production URL (change `/webhook-test/` to `/webhook/`)
          - **Best Fix**: Set workflow to "Active" mode in N8N settings
        - **Why**: Test webhooks only work for one call after activation
        
        **✅ Data Received but No Response**
        - **Cause**: Workflow processes data but doesn't respond
        - **Solution**: Add "Respond to Webhook" node at workflow end
        
        #### Debug Checklist
        - ✓ N8N is running on correct port
        - ✓ Workflow is active (not paused)
        - ✓ Webhook URL matches N8N configuration
        - ✓ "Respond to Webhook" node is present and connected
        - ✓ Response data is properly formatted
        - ✓ Network connectivity is working
        """)
    
    with doc_tabs[3]:
        st.markdown("""
        #### API Reference
        
        **Webhook Request Format**
        ```json
        {
          "company": "Tech Corp",
          "email": "contact@techcorp.com",
          "value": 10000,
          "industry": "Technology",
          "workflow": "Lead Enrichment → HubSpot → Notion",
          "timestamp": "2024-11-21T10:30:00"
        }
        ```
        
        **Expected Response Format**
        ```json
        {
          "success": true,
          "execution_id": "abc123",
          "data": {
            "company": "Tech Corp",
            "processed": true,
            "enriched_data": {...}
          }
        }
        ```
        
        **Error Response Format**
        ```json
        {
          "success": false,
          "error": "Error message",
          "status_code": 500
        }
        ```
        
        #### Testing with cURL
        ```bash
        curl -X POST http://localhost:5678/webhook-test/madison-pipeline \\
          -H "Content-Type: application/json" \\
          -d '{
            "company": "Test Corp",
            "email": "test@example.com",
            "value": 5000,
            "industry": "Technology",
            "workflow": "Lead Enrichment",
            "timestamp": "2024-11-21T10:30:00"
          }'
        ```
        """)

with tab4:
    st.markdown("### ⚙️ Settings")
    
    col1, col2 = st.columns(2)
    with col1:
        st.selectbox("Theme", ["Dark", "Light", "Auto"])
        st.selectbox("Language", ["English", "Spanish", "French"])
    with col2:
        st.checkbox("Email Notifications", value=True)
        st.checkbox("Auto-Retry Failed Workflows", value=True)
    
    if st.button("💾 Save Settings", use_container_width=True):
        st.success("✅ Settings saved successfully!")

# Footer
st.divider()
st.markdown("""
<div style='text-align: center; color: rgba(255,255,255,0.6); padding: 20px;'>
    Built with ❤️ by Shriram Azhagarasan |
    <a href='https://github.com/ShriramAzhagarasan' target='_blank' style='color: #00d4aa;'>GitHub</a> |
    <a href='https://www.linkedin.com/in/shriram-azhagarasan-613348114/' target='_blank' style='color: #00d4aa;'>LinkedIn</a> |
    <a href='https://v0-portfolio-website-one-sable.vercel.app/' target='_blank' style='color: #00d4aa;'>Portfolio</a>
</div>
""", unsafe_allow_html=True)
