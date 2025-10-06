from datetime import datetime

from langchain_core.messages import AIMessage
from langchain_core.prompts import (PromptTemplate, ChatPromptTemplate, HumanMessagePromptTemplate, MessagesPlaceholder)

prompt = PromptTemplate.from_template("请讲一个关于{topic}的故事")
print(prompt.format(topic="狗"))
prompt_value = prompt.invoke({"topic": "狗"})
print(prompt_value.to_string())
print(prompt_value.to_messages())

chat_prompt = ChatPromptTemplate.from_messages([
    ("system", "你是一个故事讲述者,请根据用户的提问进行回复，当前时间为:{now}"),
    MessagesPlaceholder("chat_history"),
    HumanMessagePromptTemplate.from_template("请讲一个关于{topic}的故事")
]).partial(now=datetime.now())

chat_prompt_value = chat_prompt.invoke({
    "chat_history": [
        ("human", "你好，我叫母校克"),
        AIMessage(content="你好,我是chatgpt,有什么可以帮到你")
    ],
    "topic": "狗"
})
print(chat_prompt_value)
print(chat_prompt_value.to_string())
