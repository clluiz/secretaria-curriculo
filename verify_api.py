from src.agent import AgentCore
from dotenv import load_dotenv
from google.genai import types

load_dotenv()

def verify():
    print("Initializing AgentCore...")
    try:
        agent = AgentCore()
        print("AgentCore initialized.")
        
        print("Sending test request...")
        response = agent.client.models.generate_content(
            model=agent.model,
            contents="Hello! say 'Gemini is working' if you can hear me.",
             config=types.GenerateContentConfig(
                system_instruction="You are a helpful assistant."
            )
        )
        print("Response received:")
        print(response.text)
        print("Verification SUCCESS!")
    except Exception as e:
        print(f"Verification FAILED: {e}")

if __name__ == "__main__":
    verify()
