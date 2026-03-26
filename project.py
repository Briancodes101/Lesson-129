import re

def clean_input(user_text):
    """
    Normalizes the input: lowercase and removes non-alphanumeric characters.
    This is a foundational NLP step called 'Preprocessing'.
    """
    # Convert to lowercase
    text = user_text.lower().strip()
    # Remove punctuation using Regular Expressions (re)
    text = re.sub(r'[^\w\s]', '', text)
    return text

def get_response(user_input):
    cleaned_text = clean_input(user_input)
    responses = {
        "hello": "Hi there! How can I help you code today?",
        "hi": "Hello! Need some help with a script?",
        "help": "I can assist with Python basics, debugging, or logic!",
        "name": "I'm your Rule-Based Coding Assistant.",
        "bye": "Happy coding! See you later.",
    }

    # Check for matches
    for key in responses:
        if key in cleaned_text:
            return responses[key]

    # Fallback response if no keywords match
    return "I'm not sure I understand. Could you try rephrasing that?"

def chat():
    print("Chatbot: Hello! Type 'bye' to exit.")
    
    while True:
        user_message = input("You: ")
        
        # Exit condition
        if clean_input(user_message) == "bye":
            print("Chatbot: Goodbye!")
            break
            
        response = get_response(user_message)
        print(f"Chatbot: {response}")

chat()