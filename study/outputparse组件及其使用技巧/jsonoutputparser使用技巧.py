import dotenv
from langchain_core.output_parsers import JsonOutputParser
from langchain_core.prompts import ChatPromptTemplate
from langchain_deepseek import ChatDeepSeek
from pydantic import BaseModel, Field

dotenv.load_dotenv()


class Joke(BaseModel):
    joke: str = Field(description="回答用户的冷笑话")
    punchline: str = Field(description="这个冷笑话的笑点")


parser = JsonOutputParser(pydantic_object=Joke)
prompt = ChatPromptTemplate.from_template("请根据用户的提问进行回答 \n {format_instructions} \n {query}").partial(
    format_instructions=parser.get_format_instructions()
)
print(prompt.format(query="请将一个程序员的冷笑话"))
llm = ChatDeepSeek(model_name="deepseek-chat")
joke = parser.invoke(llm.invoke(prompt.invoke({"query": "请讲一个程序员的冷笑话"})))
print(joke)
