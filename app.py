"""Streamlit Web Interface for Banking Bot"""
import streamlit as st
import os
from dotenv import load_dotenv
from banking_bot import BankingBot

# Load environment variables
load_dotenv()

# Set page configuration
st.set_page_config(
    page_title="Banking Bot",
    page_icon="🏦",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS
st.markdown("""
    <style>
    .main {
        padding: 2rem;
    }
    .stChat {
        max-width: 900px;
    }
    .header {
        text-align: center;
        padding: 2rem 0;
    }
    </style>
    """, unsafe_allow_html=True)

# Title and header
st.markdown("""
    <div class="header">
    <h1>🏦 Banking Assistant Bot</h1>
    <p>Powered by Mistral AI - Your 24/7 Banking Helper</p>
    </div>
    """, unsafe_allow_html=True)

# Sidebar configuration
with st.sidebar:
    st.title("⚙️ Settings")
    
    # API Key input (with default from environment)
    api_key = st.text_input(
        "Mistral AI API Key",
        value=os.getenv("MISTRAL_API_KEY", ""),
        type="password",
        help="Enter your Mistral AI API key"
    )
    
    st.markdown("---")
    
    # Clear conversation button
    if st.button("🗑️ Clear Conversation", use_container_width=True):
        if "bot" in st.session_state:
            st.session_state.bot.clear_history()
            st.session_state.messages = []
        st.success("Conversation cleared!")
    
    st.markdown("---")
    
    # Information section
    st.subheader("ℹ️ About This Bot")
    st.info("""
    This banking assistant can help you with:
    - Account inquiries
    - Balance information
    - Transaction history
    - Loan details
    - Credit card information
    - Fund transfers
    - General banking questions
    """)
    
    st.markdown("---")
    st.caption("🔒 Your privacy matters. Never share sensitive information like passwords or full account numbers.")

# Initialize session state
if "messages" not in st.session_state:
    st.session_state.messages = []

if "bot" not in st.session_state:
    st.session_state.bot = None

# Check for API key
if not api_key:
    st.warning("⚠️ Please enter your Mistral AI API key in the sidebar to get started.")
    st.info("Don't have an API key? Visit [Mistral AI](https://console.mistral.ai) to create one.")
else:
    # Initialize bot if not already done
    if st.session_state.bot is None:
        st.session_state.bot = BankingBot(api_key=api_key)
    
    # Display chat messages
    for message in st.session_state.messages:
        with st.chat_message(message["role"]):
            st.markdown(message["content"])
    
    # Chat input
    if prompt := st.chat_input("Ask me about your banking needs..."):
        # Add user message to chat history
        st.session_state.messages.append({"role": "user", "content": prompt})
        
        # Display user message
        with st.chat_message("user"):
            st.markdown(prompt)
        
        # Generate and display bot response
        with st.chat_message("assistant"):
            with st.spinner("🔄 Processing your request..."):
                try:
                    response = st.session_state.bot.chat(prompt)
                    st.markdown(response)
                    # Add bot response to chat history
                    st.session_state.messages.append({"role": "assistant", "content": response})
                except Exception as e:
                    st.error(f"❌ Error: {str(e)}")
                    st.info("Please check your API key and try again.")

# Footer
st.markdown("---")
st.markdown("""
    <div style="text-align: center; color: gray; padding: 1rem;">
    <small>Banking Bot © 2026 | Powered by Mistral AI & Streamlit</small>
    </div>
    """, unsafe_allow_html=True)
