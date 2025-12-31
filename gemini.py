#!/usr/bin/env python3
"""
Gemini API 客户端 - 简洁实用版本
支持文本生成、聊天对话、图片分析、AI资讯查询
"""

import os
from dotenv import load_dotenv
from google import genai
from google.genai import types
from PIL import Image
from datetime import datetime
import pytz

class GeminiHelper:
    def __init__(self):
        load_dotenv()
        api_key = os.getenv("GOOGLE_API_KEY")
        if not api_key:
            raise ValueError("请设置 GOOGLE_API_KEY 环境变量")
        self.client = genai.Client(api_key=api_key)

    def ask(self, question, model="gemini-2.5-flash", system_prompt=None, temperature=0.1):
        """提问并获取回答"""
        config = types.GenerateContentConfig(temperature=temperature)
        if system_prompt:
            config.system_instruction = system_prompt

        response = self.client.models.generate_content(
            model=model,
            contents=question,
            config=config
        )
        return response.text

    def chat(self):
        """开始聊天对话"""
        print("💬 Gemini 聊天助手 (输入 'quit' 退出)")
        print("-" * 50)

        chat = self.client.chats.create(model="gemini-2.5-flash")

        while True:
            user_input = input("\n👤 你: ").strip()
            if user_input.lower() in ['quit', 'exit', '退出']:
                print("\n👋 再见！")
                break

            if not user_input:
                continue

            try:
                print("\n🤖 Gemini: ", end="", flush=True)
                response = chat.send_message_stream(user_input)
                for chunk in response:
                    print(chunk.text, end="", flush=True)
                print()
            except Exception as e:
                print(f"\n❌ 错误: {e}")

    def analyze_image(self, image_path, question="请描述这张图片"):
        """分析图片"""
        if not os.path.exists(image_path):
            return f"❌ 图片文件不存在: {image_path}"

        try:
            image = Image.open(image_path)
            response = self.client.models.generate_content(
                model="gemini-2.5-flash",
                contents=[image, question]
            )
            return response.text
        except Exception as e:
            return f"❌ 分析失败: {e}"

    def get_ai_news(self):
        """获取最新 AI 资讯"""
        current_time = datetime.now(pytz.timezone('Asia/Shanghai'))
        current_date = current_time.strftime("%Y年%m月%d日")

        system_prompt = f"""
        你是专业的 AI 资讯分析师。现在是 {current_date}。
        请提供最新、最重要的 AI 行业资讯，包括：
        - 主要 AI 公司的最新发布
        - 技术突破和进展
        - 行业动态和政策变化
        - 学术研究亮点

        请确保信息准确、新颖，按重要性排序，用中文回答。
        """

        return self.ask(
            "查找最新的 AI 行业资讯和重要动态",
            system_prompt=system_prompt,
            temperature=0.3
        )

def main():
    """主菜单"""
    gemini = GeminiHelper()

    print("\n🚀 Gemini API 助手")
    print("=" * 50)

    while True:
        print("\n📋 选择功能:")
        print("1. 💬 聊天对话")
        print("2. 🤖 提问 AI")
        print("3. 📰 获取 AI 资讯")
        print("4. 🖼️ 分析图片")
        print("5. ❌ 退出")

        choice = input("\n请选择 (1-5): ").strip()

        if choice == "1":
            gemini.chat()

        elif choice == "2":
            question = input("\n❓ 请输入问题: ").strip()
            if question:
                print("\n🤖 回答:")
                print(gemini.ask(question))

        elif choice == "3":
            print("\n📰 正在获取最新 AI 资讯...")
            print(gemini.get_ai_news())

        elif choice == "4":
            image_path = input("\n🖼️ 请输入图片路径: ").strip()
            question = input("❓ 请输入问题 (默认: 请描述这张图片): ").strip()
            if not question:
                question = "请描述这张图片"

            print("\n🔍 分析结果:")
            print(gemini.analyze_image(image_path, question))

        elif choice == "5":
            print("\n👋 再见！")
            break

        else:
            print("\n❌ 无效选择，请重新输入")

if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n\n👋 再见！")
    except Exception as e:
        print(f"\n❌ 启动失败: {e}")
        print("请确保:")
        print("1. API 密钥已正确设置在 .env 文件中")
        print("2. 虚拟环境已激活")
        print("3. 依赖包已安装")