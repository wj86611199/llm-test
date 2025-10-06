import dotenv
from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import ChatPromptTemplate
from langchain_deepseek import ChatDeepSeek

dotenv.load_dotenv()
llm = ChatDeepSeek(model_name="deepseek-chat")
prompt = ChatPromptTemplate.from_template("{query}")
parser = StrOutputParser()

content = parser.invoke(llm.invoke(prompt.invoke({"query": "你好，你是"})))
print('content', content)
