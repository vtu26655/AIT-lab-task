# Simple Chatbot System in Python

def chatbot():
    print("ChatBot: Hi! I'm your chatbot. Type 'bye' to exit.\n")
    
    while True:
        user_input = input("You: ").lower()
        
        if user_input in ['hi', 'hello', 'hey']:
            print("ChatBot: Hello! How can I help you?")
        
        elif "your name" in user_input:
            print("ChatBot: I’m ChatGPT-like bot, your virtual assistant.")
        
        elif "how are you" in user_input:
            print("ChatBot: I’m great! Thanks for asking. How are you?")
        
        elif "time" in user_input:
            from datetime import datetime
            print("ChatBot:", datetime.now().strftime("The current time is %H:%M:%S"))
        
        elif "date" in user_input:
            from datetime import date
            print("ChatBot:", date.today().strftime("Today's date is %B %d, %Y"))
        
        elif "bye" in user_input:
            print("ChatBot: Goodbye! Have a nice day 😊")
            break
        
        else:
            print("ChatBot: I’m sorry, I didn’t understand that. Could you rephrase?")

# Run chatbot
chatbot()
