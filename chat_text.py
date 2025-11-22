import google.generativeai as genai
from dotenv import load_dotenv
import os

load_dotenv()
genai.configure(api_key=os.getenv("GOOGLE_API_KEY"))

def create_chat(temperature=0.7):
    """Create a new chat with specified temperature"""
    generation_config = {
        "temperature": temperature,
        "top_p": 0.95,
        "top_k": 40,
        "max_output_tokens": 8192,
    }
    
    model = genai.GenerativeModel(
        model_name='models/gemini-2.5-flash',
        generation_config=generation_config
    )
    
    return model.start_chat(history=[])

def main():
    # Ask user for temperature
    print("🤖 Gemini Interactive Chat")
    print("=" * 50)
    print("\nChoose temperature:")
    print("1. Focused (0.0) - Factual, consistent")
    print("2. Balanced (0.7) - Good for most uses")
    print("3. Creative (1.2) - More varied responses")
    print("4. Very Creative (1.8) - Experimental")
    print("5. Custom - Enter your own")
    
    choice = input("\nYour choice (1-5): ").strip()
    
    # Set temperature based on choice
    temp_map = {"1": 0.0, "2": 0.7, "3": 1.2, "4": 1.8}
    
    if choice == "5":
        try:
            temperature = float(input("Enter temperature (0.0-2.0): "))
            temperature = max(0.0, min(2.0, temperature))
        except:
            print("Invalid input, using default 0.7")
            temperature = 0.7
    else:
        temperature = temp_map.get(choice, 0.7)
    
    # Create chat
    chat = create_chat(temperature)
    
    print(f"\n✓ Chat started with temperature: {temperature}")
    print("=" * 50)
    print("Type 'quit', 'exit', or 'q' to end")
    print("Type 'new' to start fresh conversation")
    print("Type 'temp' to change temperature")
    print("=" * 50)
    
    # Chat loop
    while True:
        user_input = input("\nYou: ").strip()
        
        if user_input.lower() in ['quit', 'exit', 'q']:
            print("\n👋 Goodbye!")
            break
        
        if user_input.lower() == 'new':
            chat = create_chat(temperature)
            print("✓ Started new conversation")
            continue
        
        if user_input.lower() == 'temp':
            try:
                new_temp = float(input("New temperature (0.0-2.0): "))
                temperature = max(0.0, min(2.0, new_temp))
                chat = create_chat(temperature)
                print(f"✓ Temperature changed to {temperature}")
            except:
                print("Invalid input")
            continue
        
        if not user_input:
            continue
        
        try:
            response = chat.send_message(user_input)
            print(f"\n🤖 Assistant: {response.text}")
        except Exception as e:
            print(f"\n❌ Error: {e}")

if __name__ == "__main__":
    main()