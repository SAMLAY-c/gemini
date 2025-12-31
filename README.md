# Gemini API 客户端

简洁实用的 Google Gemini API Python 客户端。

## 🚀 快速开始

1. 激活虚拟环境：
```bash
source gemini_env/bin/activate
```

2. 运行客户端：
```bash
python gemini.py
```

## ✨ 功能特点

- 💬 **聊天对话** - 多轮对话支持
- 🤖 **智能问答** - 单次提问解答
- 📰 **AI 资讯** - 获取最新行业动态
- 🖼️ **图片分析** - 多模态输入支持
- ⚡ **流式响应** - 实时对话体验
- 🌐 **中文优化** - 完美中文支持

## 📋 使用方法

运行后选择功能：

1. **聊天对话** - 与 AI 进行连续对话
2. **提问 AI** - 单次问题咨询
3. **获取 AI 资讯** - 最新行业动态
4. **分析图片** - 图片内容理解
5. **退出** - 关闭程序

## 🔧 项目结构

```
gemini/
├── gemini_env/     # Python 虚拟环境
├── .env           # API 密钥配置
├── gemini.py      # 主程序
├── requirements.txt # 依赖包
└── README.md      # 说明文档
```

## 📦 依赖包

- google-genai
- python-dotenv
- Pillow
- pytz

## 🛠️ 安装依赖

```bash
pip install -r requirements.txt
```

## 📝 API 密钥

API 密钥已配置在 `.env` 文件中。如需更换，请修改：
```
GOOGLE_API_KEY=your_api_key_here
```