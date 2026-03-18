import random
import datetime

def chatbot():
    print("🤖 Chatbot: Hello! What's your name?")
    name = input("You: ")

    print(f"🤖 Chatbot: Nice to meet you, {name}! 😊")
    print("Type 'help' to see what I can do. Type 'bye' to exit.\n")

    while True:
        user = input(f"{name}: ").lower()

        # Exit
        if user in ["bye", "exit"]:
            print(f"🤖 Chatbot: Goodbye {name}! Have a great day 👋")
            break

        # Help menu
        elif "help" in user:
            print("""
🤖 I can respond to:
- greetings (hi, hello)
- time
- your name
- study tips
- simple weather
- jokes
""")

        # Greetings
        elif any(word in user for word in ["hi", "hello", "hey"]):
            responses = [
                f"Hello {name}! 😊",
                "Hey there! 👋",
                "Hi! How can I help you?"
            ]
            print("🤖 Chatbot:", random.choice(responses))

        # Time
        elif "time" in user:
            current_time = datetime.datetime.now().strftime("%H:%M:%S")
            print(f"🤖 Chatbot: Current time is {current_time} ⏰")

        # Name
        elif "your name" in user:
            print("🤖 Chatbot: I am your Python chatbot 🤖")

        # Study
        elif "study" in user or "exam" in user:
            print("🤖 Chatbot: Focus + consistency = success 📚🔥")

        # Joke
        elif "joke" in user:
            jokes = [
                "Why do programmers hate nature? Too many bugs 🐛",
                "Why did Python go to school? To improve its class 😂",
                "Debugging: Removing bugs like a detective 🕵️"
            ]
            print("🤖 Chatbot:", random.choice(jokes))

        # Weather (basic)
        elif "weather" in user:
            print("🤖 Chatbot: I can't check live weather yet, but you can integrate your weather app here 🌤")

        # Unknown
        else:
            print("🤖 Chatbot: Hmm... I didn't understand that 🤔")

# Run
chatbot()