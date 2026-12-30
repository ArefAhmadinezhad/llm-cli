from openai import OpenAI

def main() -> None:
    client = OpenAI(base_url="http://localhost:11434/v1", api_key="ollama")
    resp = client.chat.completions.create(
        model="qwen2.5:7b",
        messages=[
            {"role": "system", "content": "You are a concise tutor for software engineers learning about LLMs."},
            {"role": "user", "content": "what is a token? One sentence."},
        ]
    )
    print(resp.choices[0].message.content)