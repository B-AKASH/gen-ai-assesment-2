from groq import Groq

client = Groq(api_key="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")


def groq_api(user_prompt):
    response = client.chat.completions.create(
        model="openai/gpt-oss-20b",
        messages=[{"role": "user", "content": user_prompt}],
        temperature=0.6,
        max_tokens=1024,
        
    )

    return response.choices[0].message.content


prompt = input("Enter your prompt:")
output = groq_api(prompt)
print(output)

