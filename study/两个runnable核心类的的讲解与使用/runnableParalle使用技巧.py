import dotenv
from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.runnables import RunnableParallel
from langchain_deepseek import ChatDeepSeek

dotenv.load_dotenv()
joke_prompt = ChatPromptTemplate.from_template("请将一个关于{subject}的冷笑话,尽可能短一些")
poem_prompt = ChatPromptTemplate.from_template("请将一个关于{subject}的诗")
llm = ChatDeepSeek(model_name="deepseek-chat")
parser = StrOutputParser()
joke_chain = joke_prompt | llm | parser
poem_chain = poem_prompt | llm | parser
# map_chain = RunnableParallel({
#     "joke": joke_chain,
#     "poem": poem_chain
# })
map_chain = RunnableParallel(joke=joke_chain, poem=poem_chain)
resource = map_chain.invoke({"subject": "程序员"})
print(resource)
