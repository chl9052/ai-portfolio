import os
import base64
import glob
from dotenv import load_dotenv
from openai import OpenAI

# 1. 自动获取当前代码所在的绝对路径，彻底摆脱终端路径错误！
CURRENT_DIR = os.path.dirname(os.path.abspath(__file__))
DATA_DIR = os.path.join(CURRENT_DIR, "data")

# 2. 加载你的 .env 文件
load_dotenv(os.path.join(CURRENT_DIR, ".env"))

# 3. 获取密钥（同时兼容智谱和千问，你写了哪个它用哪个）
api_key = os.getenv("ZHIPU_API_KEY") or os.getenv("QWEN_API_KEY")

if not api_key:
    print("❌ 错误：.env 文件中没有找到 ZHIPU_API_KEY 或 QWEN_API_KEY，请检查！")
    exit()

# 4. 初始化智谱的客户端（兼容 OpenAI 格式）
client = OpenAI(
    api_key=api_key,
    base_url="https://open.bigmodel.cn/api/paas/v4/"
)

# 5. 智能查找文件（不管你是 .jpg 还是 .jpg.jpg，或者 .mp3，统统能认出来）
pic_files = glob.glob(os.path.join(DATA_DIR, "pic1*"))
audio_files = glob.glob(os.path.join(DATA_DIR, "student_speech*"))

def test_image():
    print("\n=== 开始测试图片识别 ===")
    if not pic_files:
        print("⚠️ 跳过图片测试：未找到 data/pic1 相关的图片，请检查文件是否放进 data 文件夹！")
        return
    
    pic_path = pic_files[0]
    print(f"✅ 找到图片：{os.path.basename(pic_path)}")
    
    # 把图片转成代码能懂的格式
    with open(pic_path, "rb") as f:
        img_base64 = base64.b64encode(f.read()).decode('utf-8')

    try:
        response = client.chat.completions.create(
            model="glm-4v-flash", # 这是智谱免费的视觉模型
            messages=[
                {
                    "role": "user",
                    "content": [
                        {"type": "text", "text": "请描述这张图片的内容，并出一道相关的汉语题目。"},
                        {
                            "type": "image_url",
                            "image_url": {"url": f"data:image/jpeg;base64,{img_base64}"}
                        }
                    ]
                }
            ]
        )
        print("\n👁️ 图像识别成功！AI 的回答是：")
        print(response.choices[0].message.content)
    except Exception as e:
        print(f"❌ 图片调用失败：{e}")

def test_audio():
    print("\n=== 开始测试音频 ===")
    if not audio_files:
        print("⚠️ 跳过音频测试：未找到 data/student_speech 相关的音频。")
        return
    
    audio_path = audio_files[0]
    print(f"✅ 找到音频：{os.path.basename(audio_path)}")
    print("✅ 找到音频（本地素材已就绪，预习阶段跳过实际云端上传）")

if __name__ == "__main__":
    print("=== 开始 W14 多模态预习测试 ===")
    test_image()
    test_audio()