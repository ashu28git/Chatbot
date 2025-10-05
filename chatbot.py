

# AIEPCM1L3 - Building a Rule-Based Chatbot
# ------------------------------------------
# Author: Ruhi
# Instructor: Asha Sharma
# Description: A rule-based chatbot for travel suggestions and jokes

import re
import random
from colorama import Fore, init

# Initialize colorama
init(autoreset=True)

# Data definitions
destinations = {
    "beaches": ["Bali", "Maldives", "Phuket"],
    "mountains": ["Swiss Alps", "Rocky Mountains", "Himalayas"],
    "cities": ["Tokyo", "Paris", "New York"]
}

jokes = [
    "Why don’t programmers like nature? Too many bugs!",
    "Why did the computer go to the doctor? Because it had a virus!",
    "Why do travelers always feel warm? Because of all their hot spots!"
]

# Helper function: Normalize user input


def normalize_input(text):
    return re.sub(r"\s+", " ", text.strip().lower())

# Function: Recommend travel destinations


def recommend():
    print(f"{Fore.CYAN}Which type of destination do you prefer? (beaches/mountains/cities){Style.RESET_ALL}")
    category = input(">> ").strip().lower()
    if category in destinations:
        suggestion = random.choice(destinations[category])
        print(f"{Fore.GREEN}🌴 How about visiting {suggestion}?{Fore.RESET}")
    else:
        print(
            f"{Fore.YELLOW}Sorry, I don’t have recommendations for that category yet.{Fore.RESET}")

# Function: Tell a random joke


def tell_joke():
    joke = random.choice(jokes)
    print(f"{Fore.MAGENTA}😂 {joke}{Fore.RESET}")

# Function: Chatbot logic


def chatbot():
    print(f"{Fore.CYAN}🤖 Hello! I'm your Travel & Fun Chatbot 🌍")
    print("Type 'recommend', 'joke', 'hello', or 'bye' to chat with me!\n")

    while True:
        user_input = normalize_input(input(f"{Fore.GREEN}>> {Fore.RESET}"))

        if re.search(r"\b(hello|hi|hey)\b", user_input):
            print(
                f"{Fore.CYAN}👋 Hello there! How can I assist you today?{Fore.RESET}")

        elif "recommend" in user_input:
            recommend()

        elif "joke" in user_input:
            tell_joke()

        elif re.search(r"\b(bye|exit|quit)\b", user_input):
            print(f"{Fore.BLUE}👋 Goodbye! Have a wonderful day ahead! ☀️{Fore.RESET}")
            break

        else:
            print(f"{Fore.YELLOW}🤔 I'm not sure how to respond to that. Try asking for a 'joke' or 'recommendation'!{Fore.RESET}")


# Run chatbot
if __name__ == "__main__":
    chatbot()
