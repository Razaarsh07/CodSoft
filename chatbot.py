rules = {
    "hello": "Hello there! How can I help you today?",
    "hi": "Hi! Nice to chat with you.",
    "how are you": "I'm a bot, so I'm always running perfectly! How are you?",
    "what is your name": "You can call me Chatbot.",
    "what can you do": "I can respond to a few simple phrases. Try asking me about the weather!",
    "weather": "I'm not connected to the internet, so I can't tell you the weather right now.",
    "age": "I don't have an age, but I was just created for this demonstration.",
    "help": "You can ask me about my name, my age, or how I'm doing.",
    "thanks": "You're welcome!",
    "thank you": "You're welcome!"
}

print("Chatbot: Hi! I'm a simple chatbot. To exit, just type 'bye'.")
while True:
    user_input = input("You: ")
    processed_input = user_input.lower().strip()

    if processed_input in ["bye", "exit"]:
        print("Chatbot: Goodbye! Have a great day.")
        break

    found_match = False

    for keyword, bot_response in rules.items():
        if keyword in processed_input:
            print(f"Chatbot: {bot_response}")
            found_match = True
            break

    if not found_match:
        print("Chatbot: I'm not sure how to respond to that. You can try asking 'help'.")