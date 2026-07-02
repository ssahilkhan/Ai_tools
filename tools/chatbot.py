import sys
import json
import random
import re


RESPONSES = {
    r"hello|hi|hey|sup": [
        "Hello! How can I help you today?",
        "Hi there! What can I do for you?",
        "Hey! How's it going?",
    ],
    r"how are you|how do you do|how are things": [
        "I'm doing great, thanks for asking!",
        "All good on my end! How about you?",
        "Doing well, ready to help!",
    ],
    r"(good|great|fine|awesome|amazing)(,|\s|$)*": [
        "Glad to hear that!",
        "That's wonderful!",
        "Awesome! What else can I help with?",
    ],
    r"(bad|sad|terrible|awful|not good)(,|\s|$)*": [
        "Sorry to hear that. I hope things get better!",
        "That's tough. Want to talk about it?",
    ],
    r"what is your name|who are you": [
        "I'm AI Bot, your assistant!",
        "You can call me AI Bot. I'm here to help!",
    ],
    r"what can you do|help|commands": [
        "I can: classify images, summarize text, analyze sentiment, generate QR codes, detect languages, and chat with you!",
        "Try me for image classification, text summarization, sentiment analysis, QR code generation, or language detection!",
    ],
    r"bye|goodbye|see you|quit|exit": [
        "Goodbye! Have a great day!",
        "See you later!",
        "Bye! Take care!",
    ],
    r"thank(s| you)": [
        "You're welcome!",
        "My pleasure!",
        "Glad I could help!",
    ],
    r"(weather|temperature|rain|sunny)": [
        "I'm a simple chatbot and don't have access to weather data. Try checking a weather website!",
        "I wish I could check the weather, but that's beyond my capabilities right now.",
    ],
    r"(joke|funny|humor)": [
        "Why don't scientists trust atoms? Because they make up everything!",
        "What do you call a fake noodle? An impasta!",
        "Why did the scarecrow win an award? Because he was outstanding in his field!",
    ],
}

FALLBACKS = [
    "Interesting! Tell me more.",
    "I see. What else is on your mind?",
    "Hmm, I'm not sure about that. Try asking me something else!",
    "That's beyond my knowledge. I can help with AI tools though!",
    "I don't have an answer for that. Want to try one of my tools instead?",
]


def get_response(user_input):
    user_input = user_input.strip().lower()
    for pattern, responses in RESPONSES.items():
        if re.search(pattern, user_input, re.IGNORECASE):
            return random.choice(responses)
    return random.choice(FALLBACKS)


def chat(return_history=False):
    print("AI Bot: Hello! I'm your AI assistant. Type 'quit' to exit.\n")
    history = []
    while True:
        try:
            user_input = input("You: ")
        except (EOFError, KeyboardInterrupt):
            print()
            break
        if user_input.lower() in ("quit", "exit", "bye"):
            response = "Goodbye! Have a great day!"
            print(f"AI Bot: {response}")
            if return_history:
                history.append({"user": user_input, "bot": response})
            break
        response = get_response(user_input)
        print(f"AI Bot: {response}")
        history.append({"user": user_input, "bot": response})
    if return_history:
        return history


if __name__ == "__main__":
    if len(sys.argv) > 1 and sys.argv[1] == "--json":
        if len(sys.argv) < 3:
            print(json.dumps({"error": "Usage: python -m tools.chatbot --json <message>"}))
            sys.exit(1)
        msg = " ".join(sys.argv[2:])
        print(json.dumps({"response": get_response(msg)}))
    else:
        chat()
