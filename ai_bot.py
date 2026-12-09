import os
from openai import OpenAI

# আপনার কপি করা GitHub টোকেনটি এখানে বসান
token = "YOUR_GITHUB_TOKEN_HERE"
endpoint = "https://models.inference.ai.azure.com"
model_name = "gpt-4o-mini" # এটি একদম ফ্রি এবং বেশ ফাস্ট

client = OpenAI(
    base_url=endpoint,
    api_key=token,
)

print("AI চালু হয়েছে! কথা বলা বন্ধ করতে 'exit' লিখুন।\n")

messages = [
    {"role": "system", "content": "তুমি একজন সহায়ক এবং বন্ধুভাবাপন্ন বাংলা AI অ্যাসিস্ট্যান্ট।"}
]

while True:
    user_input = input("আপনি: ")
    if user_input.lower() == "exit":
        break

    messages.append({"role": "user", "content": user_input})

    response = client.chat.completions.create(
        messages=messages,
        model=model_name,
        temperature=0.7,
    )

    ai_reply = response.choices[0].message.content
    print(f"\nAI: {ai_reply}\n")
    
    # চ্যাটের ইতিহাস মনে রাখার জন্য
    messages.append({"role": "assistant", "content": ai_reply})
  
