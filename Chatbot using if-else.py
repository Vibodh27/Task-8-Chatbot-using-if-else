# Task 8: Build a Chatbot using if-else
# Author: Vibodh Deshpande

def chatbot():
    print("?? ChatBot: Hello! I'm ChatBot. Type 'bye' to exit.")
    
    while True:
        user_input = input("You: ").lower()  # convert input to lowercase
        
        if user_input == "hi" or user_input == "hello":
            print("ChatBot: Hi there! How can I help you?")
            
        elif "your name" in user_input:
            print("ChatBot: I'm a simple rule-based chatbot created using Python.")
            
        elif "how are you" in user_input:
            print("ChatBot: I'm just a bunch of code, but I'm doing great! ??")
            
        elif "help" in user_input:
            print("ChatBot: Sure! You can ask me basic questions like greetings or info about me.")
            
        elif "bye" in user_input:
            print("ChatBot: Goodbye! Have a great day! ??")
            break
            
        else:
            print("ChatBot: Sorry, I didn’t understand that. Can you rephrase?")
            

if __name__ == "__main__":
    chatbot()
