from openai import OpenAI
import sys

def main() -> None:
    question = " ".join(sys.argv[1:])
    if not question:
        print("Please provide a question as a command-line argument.")
        sys.exit(1)
    client = OpenAI(base_url="http://localhost:11434/v1", api_key="ollama")
    resp = client.chat.completions.create(
        model="qwen2.5:7b",
        messages=[
            {"role": "system", "content": "You are a concise tutor for software engineers learning about LLMs. Always answer in exactly three short sentences"},
            {"role": "user", "content": question},
        ]
    )
    print(resp.choices[0].message.content)