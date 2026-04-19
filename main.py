"""Run the interactive command-line chat application."""

from dotenv import load_dotenv

from langchain_boilerplate.chain import run_chain


def main() -> None:
    # Load values from `.env` if the file exists.
    load_dotenv()

    print("Interactive LangChain chat")
    print("Type 'exit' to quit.\n")

    # Store previous messages so the model can see conversation history.
    history: list[str] = []

    while True:
        # Read one message from the user.
        user_input = input("You: ").strip()

        if not user_input:
            continue

        # Stop the program if the user wants to leave.
        if user_input.lower() in {"exit", "quit"}:
            print("Goodbye!")
            break

        # Join older messages into one block of text for the prompt.
        history_text = "\n".join(history)
        result = run_chain(user_input, history_text)

        print(f"Assistant: {result['answer']}\n")

        # Save this turn so future prompts include the conversation.
        history.append(f"User: {result['input']}")
        history.append(f"Assistant: {result['answer']}")


if __name__ == "__main__":
    # Only run the chat loop when this file is executed directly.
    main()
