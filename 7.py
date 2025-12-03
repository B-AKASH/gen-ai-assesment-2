
from groq import Groq

language = input("select the languageto translate ( tamil, malayalam, hindi): ").strip().lower()
if language in ("tamil", "hindi", "malayalam"):
    if language == "tamil":
        print("tamil is selected")
    elif language == "hindi":
        print("hindi is selected")
    elif language == "malayalam":
        print("malayalam is selected")
else:
    print("language not supported")

client = Groq(api_key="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")
response = client.chat.completions.create(
    model="llama-3.1-8b-instant",
    messages=[
        {
            "role": "system",
            "content": language + "use tanglish words to translate the text provided by the user and only sow user text in response .dont show any suggestions or additional text"
        },
        {
            "role": "user",
            "content": input("Enter the text to translate: ")
        }
    ]
)
print(response.choices[0].message.content)
