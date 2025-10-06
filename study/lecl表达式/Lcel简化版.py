import dotenv
from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import ChatPromptTemplate
from langchain_deepseek import ChatDeepSeek

dotenv.load_dotenv()
prompt = ChatPromptTemplate.from_template("{query}")
llm = ChatDeepSeek(model_name="deepseek-chat")
parser = StrOutputParser()
