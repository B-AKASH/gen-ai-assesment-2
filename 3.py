from groq import Groq

client = Groq(api_key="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")


def groq_api(user_prompt):
    response = client.chat.completions.create(
        model="openai/gpt-oss-20b",
        messages=[{"role": "user", "content": user_prompt}],
        temperature=1,
        max_completion_tokens=1024,
        stop=None,
    )

    return response.choices[0].message.content


prompts = []

for i in range(5):
    prompt = input("Enter the prompt:")
    prompts.append(prompt)

for prompt in prompts:
    output = groq_api(prompt)
    print(output)