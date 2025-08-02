def get_reply(user_input):
    user_input = user_input.lower().strip()
    if user_input in ["hello", "hi"]:
        return "Hi!"
    elif user_input in ["how are you", "how are you?"]:
        return "I'm fine, thanks!"
    elif user_input in ["bye", "goodbye"]:
        return "Goodbye!"
    else:
        return "Sorry, I didn't understand that."

print("Welcome to the basic chatbot! (Type 'bye' to exit.)")

while True:
    user_message = input("You: ")
    reply = get_reply(user_message)
    print("Bot:", reply)
    if user_message.lower().strip() in ["bye", "goodbye"]:
        break
