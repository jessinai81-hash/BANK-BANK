import pandas as pd
from mistralai import Mistral

# Initialize Mistral client
client = Mistral(api_key="eHPEqOB8AHtV5SHAXJNM8ZxWOWVqVVkJ")

# Load FAQ data
csv_path = r"c:\Users\jessi\BANKING _new project\hbdb_banking_faqs (2) (1).csv"
faq_df = pd.read_csv(csv_path)

# Create context from FAQ
def create_faq_context():
    """Create a context string from the FAQ data"""
    faq_text = "HBDB Banking FAQs:\n\n"
    for idx, row in faq_df.iterrows():
        faq_text += f"Q: {row['Question']}\nA: {row['Answer']}\n\n"
    return faq_text

def get_bot_response(user_question, stream=False):
    """Get response from Mistral Large based on user question"""
    faq_context = create_faq_context()
    
    system_prompt = """You are a helpful HBDB banking assistant. You answer customer questions about HBDB banking services, accounts, and features based on the provided FAQ data. 
    
Be friendly, professional, and concise. If a question is not covered in the FAQ, politely let the customer know and suggest contacting HBDB customer service.

Banking FAQ Knowledge Base:
""" + faq_context

    messages = [
        {"role": "user", "content": user_question}
    ]
    
    if stream:
        response = client.messages.stream(
            model="mistral-large-latest",
            messages=messages,
            system=system_prompt,
            max_tokens=1024,
        )
        return response
    else:
        response = client.messages.create(
            model="mistral-large-latest",
            messages=messages,
            system=system_prompt,
            max_tokens=1024,
        )
        return response.content[0].text

if __name__ == "__main__":
    # Test the bot
    test_question = "How do I open a savings account?"
    print(f"User: {test_question}")
    response = get_bot_response(test_question)
    print(f"Bot: {response}")
