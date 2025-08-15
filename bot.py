from datetime import datetime
import random

print("🤖 ChatBot: Hello! I’m your friendly chatbot. Type 'bye' to exit.")

while True:
    user_input = input("You: ").lower()

    # Greetings
    if "hello" in user_input or "hi" in user_input or "hey" in user_input:
        print("🤖 ChatBot: Hey there! How’s your day going?")

    # How are you
    elif "how are you" in user_input:
        print("🤖 ChatBot: I’m just a bot, but I’m doing great! How about you?")

    # Name
    elif "your name" in user_input:
        print("🤖 ChatBot: I’m ChatBot 2.0, here to chat and make your day better!")

    # Help
    elif "help" in user_input:
        print("🤖 ChatBot: You can ask me about time, date, weather, jokes, facts, or just chat!")

    # Time
    elif "time" in user_input:
        print("🤖 ChatBot: The current time is", datetime.now().strftime("%H:%M:%S"))

    # Date
    elif "date" in user_input:
        print("🤖 ChatBot: Today's date is", datetime.now().strftime("%Y-%m-%d"))

    # Weather
    elif "weather" in user_input:
        print("🤖 ChatBot: I can’t fetch live weather, but in my world it’s always sunny 🌞")

    # Jokes
    elif "joke" in user_input:
        jokes = [
            "Why do programmers prefer dark mode? Because light attracts bugs! 🐛",
            "Why was the computer cold? It left its Windows open! 🪟",
            "I told my computer I needed a break, and it said 'No problem — I’ll go to sleep.' 😴"
        ]
        print("😂 ChatBot:", random.choice(jokes))

    # Facts
    elif "fact" in user_input:
        facts = [
            "Honey never spoils — archaeologists have found pots of honey in ancient tombs that are over 3,000 years old!",
            "Bananas are berries, but strawberries aren’t! 🍓",
            "Sharks existed before trees! 🌳🦈"
        ]
        print("📚 ChatBot:", random.choice(facts))

    # Bye
    elif "bye" in user_input:
        print("🤖 ChatBot: Goodbye! It was nice talking to you. 👋")
        break

    # Default response
    else:
        print("🤖 ChatBot: Hmm… I’m not sure about that. Can you rephrase?")
