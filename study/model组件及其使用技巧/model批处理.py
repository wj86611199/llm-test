from datetime import datetime

import dotenv
from langchain_core.prompts import ChatPromptTemplate
from langchain_deepseek import ChatDeepSeek

dotenv.load_dotenv()

prompt = ChatPromptTemplate.from_messages([
    ("system", "你是openai开发的聊天机器人，请回答用户的问题，现在的时间是{now}"),
    ("human", "{query}")
]).partial(now=datetime.now())

llm = ChatDeepSeek(model_name="deepseek-chat")
ai_message = llm.batch([
    prompt.invoke({"query": "现在是几点,请讲一个程序员的冷笑话"}),
    prompt.invoke({"query": "你好，你是？ "}),
])
for message in ai_message:
    print(f"{message.content}")
    print("===================")
