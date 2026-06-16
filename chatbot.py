import sys


def respond(message: str) -> str:
    m = message.strip().lower()
    if not m:
        return "Please say something."

    greetings = ("hi", "hello", "hey", "good morning", "good afternoon", "good evening")
    exits = ("bye", "exit", "quit", "goodbye", "see you")

    if any(m.startswith(g) for g in greetings) or any(g in m for g in ("hi", "hello", "hey")):
        return "Hello! How can I help you today?"

    if "how are you" in m:
        return "I'm a simple rule-based chatbot, running fine!"

    if "help" in m or "commands" in m:
        return "I understand greetings, 'help', and exit commands like 'bye' or 'quit'."

    if any(e in m for e in exits):
        return "Goodbye! Have a great day."

    if "your name" in m or "who are you" in m:
        return "I'm a small rule-based chatbot."

    return "Sorry, I don't understand that. Try 'help'."


def interactive_loop() -> None:
    print("Simple Rule-Based Chatbot. Type 'help' for commands. Type 'bye' or 'exit' to quit.")
    while True:
        try:
            user = input("You: ")
        except (EOFError, KeyboardInterrupt):
            print("\nBot: Goodbye!")
            break

        if not user:
            print("Bot: Please say something.")
            continue

        normalized = user.strip().lower()
        if normalized in ("bye", "exit", "quit"):
            print("Bot: Goodbye!")
            break

        print("Bot:", respond(user))


if __name__ == "__main__":
    if "--test" in sys.argv:
        samples = [
            "Hi",
            "How are you?",
            "help",
            "Tell me your name",
            "What's the weather?",
            "Bye",
        ]
        for s in samples:
            print("You:", s)
            print("Bot:", respond(s))
        sys.exit(0)

    interactive_loop()
