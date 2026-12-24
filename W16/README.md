# 国际中文教学智能体 Capstone v2.0

## 功能简介
基于 Streamlit 和智谱大模型 API 构建的国际中文教学助手，支持学生作文批改、三段式反馈（优点/问题/修改建议）和情绪标签输出。

## 安装
pip install streamlit openai python-dotenv

## 启动
在 `week15_部署` 目录下运行：
streamlit run app.py

启动后浏览器打开 `http://localhost:8501`。

## 已知限制
- 需要本地 `.env` 文件配置 `ZHIPU_API_KEY`，密钥不随仓库提交。
- 当前主要演示作文批改和情绪标签；语音链路作为后续增强项。
- 所有测试作文和素材均为自编/脱敏内容，未使用真实学生隐私数据。
## 演示视频
百度网盘链接：通过网盘分享的文件：capstone_demo.mp4
链接: https://pan.baidu.com/s/1eWyqpfrFijpn28-yFxNKBQ?pwd=hfur 
提取码： hfur
-
-
