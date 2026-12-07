from dotenv import load_dotenv
from langchain.chat_models import init_chat_model

load_dotenv()  # 从 .env 读取 DEEPSEEK_API_KEY

model = init_chat_model("deepseek:deepseek-flash")

response = model.invoke("用一句话介绍一下 LangChain")
print(response.text)
