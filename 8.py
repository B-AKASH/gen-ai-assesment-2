from groq import Groq

client = Groq(api_key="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")


def groq_api(system_prompt, user_prompt):
    response = client.chat.completions.create(
        model="openai/gpt-oss-20b",
        messages=[
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": user_prompt},
        ],
        temperature=1,
        max_completion_tokens=1024,
        stop=None,
    )

    return response.choices[0].message.content


def system_prompt_template(prompts, responses):
    return f"You are act as a history storage.user prompt list:{prompts},respnses list:{responses}.I have given user prompts and responses. again ask about the question you can input from previous response."


prompts = []
responses = []

while True:
    user_prompt = input("Enter Your Prompt:")
    if user_prompt.lower() == "exit":
        break
    else:
        prompts.append(user_prompt)
        system_prompt = system_prompt_template(prompts, responses)
        output = groq_api(system_prompt, user_prompt)
        print(output)