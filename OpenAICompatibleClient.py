import os
from openai import OpenAI

class OpenAICompatibleClient:
    """
    一个用于调用任何兼容OpenAI接口的LLM服务的客户端。
    """
    def __init__(self, model: str, api_key: str, base_url: str):
        self.model = model
        self.client = OpenAI(api_key=api_key, base_url=base_url)

    def generate(self, prompt: str, system_prompt: str) -> str:
        """调用LLM API来生成回应。"""
        print("正在调用大语言模型...")
        try:
            messages = [
                {'role': 'system', 'content': system_prompt},
                {'role': 'user', 'content': prompt}
            ]
            response = self.client.chat.completions.create(
                model=self.model,
                messages=messages,
                stream=False
            )
            answer = response.choices[0].message.content
            print("大语言模型响应成功。")
            return answer
        except Exception as e:
            print(f"调用LLM API时发生错误: {e}")
            return "错误:调用语言模型服务时出错。"

if __name__ == '__main__':
    API_KEY = "sk-HZ030xywa8DGMkPEFc1d2a3e8cDd489298Ca28Ae41FcCeC0"
    BASE_URL = "https://aihubmix.com/v1"
    MODEL_ID = "coding-glm-4.7-free"
    TAVILY_API_KEY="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"
    os.environ['TAVILY_API_KEY'] = TAVILY_API_KEY

    llm = OpenAICompatibleClient(
        model=MODEL_ID,
        api_key=API_KEY,
        base_url=BASE_URL
    )