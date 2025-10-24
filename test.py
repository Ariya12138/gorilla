import json
import ujson as json
from openai import OpenAI
import os,sys
from tqdm import tqdm
from IPython import embed

sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))).rsplit('/', 1)[0])

os.environ["OPENAI_API_KEY"] = "0722c27a-d095-4b26-b123-253c414840ec"
# url无需添加具体接口的后缀，openai的sdk会自动补全
# 若是通过http方式调用则需要完整的接口url
os.environ["OPENAI_API_BASE"] = "http://gpt-proxy.jd.com/gateway/azure"

prompt = """
中国的首都是？
""".lstrip()

def invoke(prompt):
    client = OpenAI(
        api_key=os.environ["OPENAI_API_KEY"],
        base_url=os.environ["OPENAI_API_BASE"],
    )
    # 此处传入headers中的Authorization 与在client传api_key是一样的
    headers  = {
        "Content-Type": "application/json",
        "Authorization": f"Bearer {os.environ['OPENAI_API_KEY']}"
    }

    # 本示例为请求聊天完成接口，如果需要请求别的接口请修改
    response = client.chat.completions.create(
        model= "DeepSeek-V3-baidu",#"DeepSeek-V3-baidu",#"Chatrhino-81B-Pro",#"gpt-4o",
        messages=[{"role": "system", "content": "你是一个有用的AI助手，请准确回答用户的问题。"}, {"content": prompt, "role": "user"}],
        temperature=0.8,
        max_tokens=1024,
        stream=False,
        # 入参时erp改为不必填 但如果输入了erp会校验erp是否真实存在，erp仅用于观测实际调用人
        extra_body={"erp": ""},
        # 请求头
        extra_headers=headers

    )

    output = response.choices[0].message.content
    return output


def main():
    output = invoke(prompt)
    print(output)

if __name__ == '__main__':
    main()