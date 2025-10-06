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
response = llm.stream(prompt.invoke({"query": "你能简单介绍下LLM和LLMops吗"}))
for res in response:
    print(res.content, flush=True, end="")
