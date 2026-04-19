# LangChain Boilerplate

A minimal Python boilerplate project for building chains with LangChain and Ollama.

## Features

- Clean project structure
- Runnable sample chain
- Ollama chat model integration
- Environment configuration support
- `requirements.txt` for quick setup
- `pyproject.toml` for modern Python packaging

## Project Structure

```text
.
|-- langchain_boilerplate/
|   |-- __init__.py
|   |-- chain.py
|   |-- settings.py
|   `-- utils.py
|-- .env.example
|-- examples/
|-- main.py
|-- pyproject.toml
|-- requirement.txt
|-- requirements-dev.txt
`-- requirements.txt
```

## Setup

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
pip install -r requirements.txt
Copy-Item .env.example .env
```

## Start Ollama

Install and run Ollama locally, then pull a model:

```powershell
ollama serve
ollama pull llama3.2
```

If `ollama serve` is already running in the background, you only need the `pull` command.

## Run

```powershell
python main.py
```

This starts an interactive terminal chat. Type `exit` to stop.

## Small LangChain Example

If you want a plain LangChain example, run:

```powershell
python examples\langchain_ollama_example.py
```

Example:

```python
from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import ChatPromptTemplate
from langchain_ollama import ChatOllama

prompt = ChatPromptTemplate.from_template("Answer simply: {question}")
model = ChatOllama(model="llama3.2")
parser = StrOutputParser()

chain = prompt | model | parser
result = chain.invoke({"question": "What is Python?"})
print(result)
```

This is a LangChain chain:

1. `prompt` builds the message
2. `model` sends it to Ollama
3. `parser` converts the output to plain text

That example is just a simple LangChain pipeline.

## Line By Line Meaning

Below is the same basic LangChain example with the meaning of each line:

```python
from langchain_core.output_parsers import StrOutputParser
```
Imports the parser that converts the model output into plain text.

```python
from langchain_core.prompts import ChatPromptTemplate
```
Imports the prompt template helper used to build a reusable prompt.

```python
from langchain_ollama import ChatOllama
```
Imports the Ollama chat model wrapper from LangChain.

```python
prompt = ChatPromptTemplate.from_template("Answer simply: {question}")
```
Creates a prompt template.
`{question}` is a placeholder that will be replaced with real user input.

```python
model = ChatOllama(model="llama3.2")
```
Creates the model object and tells LangChain to use the local Ollama model named `llama3.2`.

```python
parser = StrOutputParser()
```
Creates a parser that turns the model response into a normal Python string.

```python
chain = prompt | model | parser
```
Connects the three parts into one pipeline:
prompt -> model -> parser

```python
result = chain.invoke({"question": "What is Python?"})
```
Runs the chain and passes input for the `{question}` placeholder.

```python
print(result)
```
Prints the final plain-text answer.

## Project Code Meaning

The main boilerplate file is [langchain_boilerplate/chain.py](</d:/Python Projects/langchainEx/langchain_boilerplate/chain.py>).

```python
from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import ChatPromptTemplate
from langchain_ollama import ChatOllama
```
These imports bring in the parser, prompt builder, and Ollama model class.

```python
from .settings import settings
from .utils import normalize_text
```
These imports load local project helpers.
`settings` gives access to config values, and `normalize_text` cleans extra spaces from user input.

```python
def build_chain():
```
Defines a function whose job is to create and return the full LangChain pipeline.

```python
prompt = ChatPromptTemplate.from_template(
    "You are a helpful assistant for {app_name}. Answer clearly and briefly.\n\n"
    "Conversation so far:\n{history}\n\n"
    "User: {question}\n"
    "Assistant:"
)
```
Builds the prompt template used for every request.
`{app_name}`, `{history}`, and `{question}` are placeholders filled at runtime.

```python
model = ChatOllama(
    model=settings.ollama_model,
    base_url=settings.ollama_base_url,
    temperature=settings.ollama_temperature,
)
```
Creates the Ollama model using values from your `.env` settings.

```python
parser = StrOutputParser()
```
Makes sure the reply comes back as plain text instead of a richer message object.

```python
return prompt | model | parser
```
Returns the full chain pipeline.

```python
chain = build_chain()
```
Creates the chain once so the rest of the app can reuse it.

```python
def run_chain(user_input: str, history: str = "") -> dict[str, str]:
```
Defines a helper function that accepts the latest user message and optional chat history.

```python
normalized_input = normalize_text(user_input)
```
Cleans up extra spaces from the user input.

```python
answer = chain.invoke(
    {
        "app_name": settings.app_name,
        "history": history or "No previous conversation.",
        "question": normalized_input,
    }
)
```
Runs the chain and fills the prompt placeholders with real values.

```python
except Exception as exc:
```
If Ollama is not running or the model is missing, the code catches the error instead of crashing.

```python
return {
    "input": user_input,
    "normalized_input": normalized_input,
    "model": settings.ollama_model,
    "answer": answer,
}
```
Returns a simple dictionary with the original input, cleaned input, model name, and answer.

## Optional Development Dependencies

```powershell
pip install -r requirements-dev.txt
pytest
```

## What the Example Does

The sample chain:

1. Receives user input
2. Normalizes the input text
3. Builds a prompt
4. Sends the prompt to an Ollama model
5. Returns plain text output

By default, the project uses these environment values:

```env
OLLAMA_MODEL=llama3.2
OLLAMA_BASE_URL=http://localhost:11434
OLLAMA_TEMPERATURE=0
```

If Ollama is not running or the model is missing, the app returns a friendly error message instead of crashing.
