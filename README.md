# llm-cli

A small command-line tool that sends a question to a local LLM and prints a short answer. I built it to learn how LLM APIs work.

## Run it

You need uv and Ollama.

    ollama pull qwen2.5:7b
    uv run llm-cli "What is RAG?"

## What I learned

- A system prompt sets rules for every answer. Here, the model always answers in three short sentences.
- My first requests failed with a 502 error, because my system proxy was catching calls to localhost. I fixed it by setting NO_PROXY:

    $env:NO_PROXY="localhost,127.0.0.1"