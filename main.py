# Import the Google Generative AI library 
from google import genai 

# Import load_dotenv to read API key from .env file 
from dotenv import load_dotenv 

# Import os to access environment variables 
import os 

load_dotenv() 

api_key = os.getenv("GEMINI_API_KEY") 

if not api_key: 
    raise ValueError( 
        "GEMINI_API_KEY is not set in the environment variables." 
    ) 

client = genai.Client(api_key=api_key) 

model_name = "gemini-3.5-flash-lite" 

chat = client.chats.create( 
    model=model_name 
) 

def chat_with_gemini(prompt): 

    response = chat.send_message(prompt) 

    return response.text 

  
print("\n====================================") 
print("       MY AI CHATBOT") 
print("====================================") 

print("Hello! I am your AI chatbot.") 
print("Ask me anything.") 

print("Type 'exit' to close the chatbot.") 

print("------------------------------------") 


while True: 

    prompt = input("\nYou: ") 
    prompt = prompt.strip() 

    if prompt == "": 
        print("Please enter a valid prompt.") 
        continue 

    if prompt.lower() == "exit": 
        print("Exiting the chatbot. Goodbye!") 
        break 
 
    try: 
      reply = chat_with_gemini(prompt) 
      print("\nChatbot: ", reply) 
    except Exception as e: 
      print("\n error: ", e) 

 

