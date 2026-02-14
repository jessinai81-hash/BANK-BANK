import streamlit as st
import pandas as pd
from mistralai import Mistral

# Set page config
st.set_page_config(page_title="HBDB Banking Bot", page_icon="🏦", layout="wide")

# Initialize Mistral client
client = Mistral(api_key="eHPEqOB8AHtV5SHAXJNM8ZxWOWVqVVkJ")

# Load FAQ data
@st.cache_resource
def load_faq_data():
    csv_path = r"c:\Users\jessi\BANKING _new project\hbdb_banking_faqs (2) (1).csv"
    return pd.read_csv(csv_path)

# Initialize session state for chat history
if "messages" not in st.session_state:
    st.session_state.messages = []

# Create FAQ context
def create_faq_context(faq_df):
    faq_text = "HBDB Banking FAQs:\n\n"
    for idx, row in faq_df.iterrows():
        faq_text += f"Q: {row['Question']}\nA: {row['Answer']}\n\n"
    return faq_text

def get_bot_response(user_question, faq_df):
    faq_context = create_faq_context(faq_df)
    
    system_prompt = """You are a helpful and friendly HBDB banking assistant. Answer customer questions about HBDB banking based on the provided FAQ data. Be professional and concise.

Banking FAQ Knowledge Base:
""" + faq_context

    messages = [
        {"role": "user", "content": user_question}
    ]
    
    response = client.messages.create(
        model="mistral-large-latest",
        messages=messages,
        system=system_prompt,
        max_tokens=1024,
    )
    return response.content[0].text

# Main UI
st.title("🏦 HBDB Banking Bot")
st.write("Your friendly banking assistant powered by Mistral AI")

# Load FAQ data
try:
    faq_df = load_faq_data()
    st.info(f"Knowledge Base: {len(faq_df)} FAQs loaded")
except Exception as e:
    st.error(f"Error loading FAQ data: {e}")
    st.stop()

# Display chat history
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# Input area
user_input = st.chat_input("Ask me anything about HBDB banking...")

if user_input:
    # Add user message to session state
    st.session_state.messages.append({"role": "user", "content": user_input})
    
    # Display user message
    with st.chat_message("user"):
        st.markdown(user_input)
    
    # Get bot response
    with st.spinner("Thinking..."):
        try:
            bot_response = get_bot_response(user_input, faq_df)
        except Exception as e:
            bot_response = f"Error: {str(e)}"
    
    # Add bot response to session state
    st.session_state.messages.append({"role": "assistant", "content": bot_response})
    
    # Display bot response
    with st.chat_message("assistant"):
        st.markdown(bot_response)

# Sidebar
with st.sidebar:
    st.header("About This Bot")
    st.write("AI-powered banking assistant for HBDB")
    
    if st.button("Clear Chat History"):
        st.session_state.messages = []
        st.rerun()
