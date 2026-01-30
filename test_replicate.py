import os
import replicate
from dotenv import load_dotenv

load_dotenv()

api_key = os.getenv('REPLICATE_API_KEY')
print(f"API Key present: {bool(api_key)}")

try:
    client = replicate.Client(api_token=api_key)
    print("Client initialized")
    
    # Try a known working model first
    print("Testing Llama-3-8B...")
    output = client.run(
        "meta/meta-llama-3-8b-instruct",
        input={"prompt": "Hello", "max_tokens": 10}
    )
    print(f"Llama output: {''.join(output)}")
    
    # Try the requested o4-mini
    print("\nTesting openai/o4-mini...")
    output = client.run(
        "openai/o4-mini",
        input={"prompt": "Hello", "max_tokens": 10}
    )
    print(f"o4-mini output: {''.join(output)}")

except Exception as e:
    print(f"\nError: {str(e)}")
