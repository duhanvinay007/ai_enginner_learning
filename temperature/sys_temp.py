import os
from pathlib import Path
from dotenv import load_dotenv
from groq import Groq

load_dotenv()
my_api_key=os.getenv("GROQ_API_KEY")

if not my_api_key:
    raise ValueError("API KEY IS NOT GIVEN")

client=Groq(api_key=my_api_key)
model = "openai/gpt-oss-20b"
role="user"
prompt="i love you"

message_system = {
    "role" : "system",
    "content" : "you are my strict boss" 

}
message={
    "role": role,
    "content": prompt
}

messages=[message_system, message]

response=client.chat.completions.create(model=model, messages = messages)
print(response)

print("DUHAN")
print("###########################################")

answer=response.choices[0].message.content
print(answer)