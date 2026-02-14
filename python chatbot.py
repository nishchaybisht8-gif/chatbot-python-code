import re
import random

class SimpleChatbot:
    def __init__(self, name):
        self.name = name
        self.responses = {
            r'hello|hi|hey': [
                f"Hello! I'm {self.name}. How can I help you?",
                f"Hi there! Nice to meet you!",
                f"Hey! What's on your mind?"
            ],
            r'how are you': [
                "I'm doing great, thanks for asking!",
                "I'm functioning well! How about you?",
                "All systems operational!"
            ],
            r'your name': [
                f"My name is {self.name}",
                f"I'm {self.name}, your virtual assistant"
            ],
            r'bye|goodbye|exit': [
                "Goodbye! Have a great day!",
                "See you later!",
                "Bye! Come back anytime!"
            ],
            r'thanks|thank you': [
                "You're welcome!",
                "Happy to help!",
                "Anytime!"
            ],
            r'weather': [
                "I'm not connected to weather services, but I hope it's nice outside!",
                "I can't check weather, but you might want to look outside!"
            ],
            r'joke': [
                "Why don't scientists trust atoms? Because they make up everything!",
                "What do you call a fake noodle? An impasta!",
                "Why did the scarecrow win an award? Because he was outstanding in his field!"
            ],
            r'help': [
                "I can respond to greetings, tell jokes, answer basic questions, or just chat!",
                "Try saying: hello, how are you, tell me a joke, or ask my name"
            ]
        }
        
    def get_response(self, user_input):
        # Convert to lowercase for matching
        user_input = user_input.lower()
        
        # Check each pattern
        for pattern, responses in self.responses.items():
            if re.search(pattern, user_input):
                return random.choice(responses)
        
        # Default responses if no pattern matches
        default_responses = [
            "That's interesting! Tell me more.",
            "I'm not sure I understand. Could you rephrase that?",
            "Hmm, I'm still learning. Can you ask something else?",
            f"As {self.name}, I'm still developing my responses!",
            "Interesting! What else would you like to discuss?"
        ]
        return random.choice(default_responses)
    
    def chat(self):
        print(f"🤖 {self.name}: Hello! I'm {self.name}, your chatbot. Type 'bye' to exit.")
        
        while True:
            user_input = input("You: ").strip()
            
            if user_input.lower() in ['exit', 'quit']:
                print(f"🤖 {self.name}: Goodbye! 👋")
                break
            
            response = self.get_response(user_input)
            print(f"🤖 {self.name}: {response}")

# Example usage
if __name__ == "__main__":
    bot = SimpleChatbot("Chatty")
    bot.chat()