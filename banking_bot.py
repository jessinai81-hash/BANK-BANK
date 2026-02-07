"""Banking Bot using Mistral AI"""
from mistralai import Mistral

class BankingBot:
    def __init__(self, api_key: str):
        """Initialize the banking bot with Mistral AI client"""
        self.client = Mistral(api_key=api_key)
        self.model = "mistral-large-latest"
        self.conversation_history = []
        
        # System prompt for banking assistant
        self.system_prompt = """You are a helpful banking assistant bot. You can help users with:
- Account information and balance inquiries
- Transaction history
- Loan information
- Credit card details
- Fund transfers
- Savings accounts
- Investment advice
- General banking questions

Always be professional, secure, and helpful. Never ask for sensitive information like full account numbers or passwords.
If you don't know something, admit it and suggest they contact their bank directly."""
    
    def chat(self, user_message: str) -> str:
        """Send a message to the banking bot and get a response"""
        # Add user message to history
        self.conversation_history.append({
            "role": "user",
            "content": user_message
        })
        
        # Get response from Mistral AI
        response = self.client.chat(
            model=self.model,
            messages=[
                {"role": "system", "content": self.system_prompt},
                *self.conversation_history
            ]
        )
        
        # Extract response content
        assistant_message = response.choices[0].message.content
        
        # Add assistant response to history
        self.conversation_history.append({
            "role": "assistant",
            "content": assistant_message
        })
        
        return assistant_message
    
    def clear_history(self):
        """Clear conversation history"""
        self.conversation_history = []
    
    def get_banking_info(self) -> str:
        """Get general banking information"""
        return self.chat("What services do you offer as a banking assistant?")
