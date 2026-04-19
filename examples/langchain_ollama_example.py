"""Small standalone example showing the basic LangChain flow."""

from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import ChatPromptTemplate
from langchain_ollama import ChatOllama


def main() -> None:
    # Create a prompt template with one placeholder called `question`.
    prompt = ChatPromptTemplate.from_template(
        "Answer the following question in simple words:\n\nQuestion: {question}"
    )
    # Pick the Ollama model to use.
    model = ChatOllama(model="llama3.2", temperature=0)
    # Convert the model's answer into plain text.
    parser = StrOutputParser()

    # Build one simple pipeline.
    chain = prompt | model | parser

    # This value is inserted into the `{question}` placeholder above.
    question = "What is LangChain?"
    # Run the chain once.
    result = chain.invoke({"question": question})

    print(f"Question: {question}")
    print(f"Answer: {result}")


if __name__ == "__main__":
    # Run the example only when this file is executed directly.
    main()
