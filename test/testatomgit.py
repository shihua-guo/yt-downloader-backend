import os
from openai import OpenAI

client = OpenAI(
    base_url="https://api-ai.gitcode.com/v1",
    api_key="vvbHkCsZ_w82fzaEsS9yyt4r",
)

stream = client.chat.completions.create(
    model="Qwen/Qwen3.5-397B-A17B",
    messages=[
        {
            "role": "user",
            "content": [
                
                {
                    "type": "text",
                    "text": "你好"
                }
            ]
        }
    ],
    stream=True,
    max_tokens=1024,
    temperature=0.7
)
for chunk in stream:
    print(chunk.choices[0].delta.content, end = "")
