"""Basic test for the LangChain helper function."""

from langchain_boilerplate.chain import run_chain


def test_run_chain_returns_expected_shape() -> None:
    # Call the helper with extra spaces so we can verify normalization too.
    result = run_chain("  hello   langchain  ")

    # Check that the function returns the keys and shapes we expect.
    assert result["input"] == "  hello   langchain  "
    assert result["normalized_input"] == "hello langchain"
    assert result["model"] == "llama3.2"
    assert isinstance(result["answer"], str)
