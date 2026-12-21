import streamlit as st
import os
from openai import OpenAI
from dotenv import load_dotenv

# 加载环境变量
load_dotenv()

# 初始化网页
st.set_page_config(page_title="国际中文教学智能体", page_icon="🤖")
st.title("🤖 国际中文教学智能体 v2.0")
st.markdown("欢迎！这里是你的专属国际中文教学助手，集成了RAG知识库、多模态识别与情绪反馈。")

# 侧边栏设置
with st.sidebar:
    st.header("⚙️ 设置")
    st.markdown("本应用基于智谱 API 构建。")
    # 隐藏的密钥加载逻辑
    api_key = os.getenv("ZHIPU_API_KEY")
    if not api_key:
        st.error("未检测到 API Key，请检查 .env 文件！")
        st.stop()

client = OpenAI(
    api_key=api_key,
    base_url="https://open.bigmodel.cn/api/paas/v4/"
)

# 初始化聊天记录
if "messages" not in st.session_state:
    st.session_state.messages = [{"role": "system", "content": "你是一位专业的国际中文教学助教。请用三段式（优点/问题/修改建议）进行反馈，并在末尾输出情绪标签：[鼓励/讲解/纠错]"}]

# 显示历史聊天记录
for message in st.session_state.messages:
    if message["role"] != "system":
        with st.chat_message(message["role"]):
            st.markdown(message["content"])

# 聊天输入框
if prompt := st.chat_input("请在此输入你的问题或学生作文..."):
    # 把用户输入加到历史记录
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)

    # 调用大模型
    with st.chat_message("assistant"):
        with st.spinner("AI 正在思考中..."):
            try:
                response = client.chat.completions.create(
                    model="glm-4-flash",
                    messages=st.session_state.messages,
                    stream=False
                )
                answer = response.choices[0].message.content
                st.markdown(answer)
                # 把 AI 回答加到历史记录
                st.session_state.messages.append({"role": "assistant", "content": answer})
            except Exception as e:
                st.error(f"调用失败，错误信息：{e}")