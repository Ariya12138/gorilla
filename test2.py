from openai import OpenAI
import os

os.environ["OPENAI_API_KEY"] = "pk-2d081640-93a6-47da-b435-d978f64bbdd5"
os.environ["OPENAI_API_BASE"] = "http://ai-api.jdcloud.com/v1"

client = OpenAI(
    api_key=os.environ["OPENAI_API_KEY"],
    base_url=os.environ["OPENAI_API_BASE"],
)

model = "Qwen3-8B"
model = "Gemini-2.5-pro"

# model = "DeepSeek-V3-0324"

# model = "Kimi-K2"
# model = "GLM-4.5"
# model = "Qwen3-235B-A22B"
prompt = "帮我解释AB实验中的MDE？"

messages = [{"role": "user", "content": prompt}]
response = client.chat.completions.create(
    model=model,
    messages=messages,
    temperature=0,
    stream=False,
    extra_body={"erp": ""}
)

for choice in response.choices:
    print(choice.message.content)
    print(response)