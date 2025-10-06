from operator import itemgetter

import dotenv
from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import ChatPromptTemplate
from langchain_deepseek import ChatDeepSeek

dotenv.load_dotenv()


def retrieval(query: str) -> str:
    # 一个模拟的检索器函数
    print("正在检索query")
    return "我是幕小课"


prompt = ChatPromptTemplate.from_template("""请根据用户的问题回答，可以参考对应的上下文进行生成
 <context>
   {context}
 </context>
 用户的提问是: {query}
""")
llm = ChatDeepSeek(model_name="deepseek-chat")
output_parser = StrOutputParser()
chain = {
            "context": lambda x: retrieval(x["query"]),
            "query": itemgetter("query")
        } | prompt | llm | output_parser
content = chain.invoke({
    
    "query": "你好，我是谁"
})

print(content)
