from langchain_core.prompts import PromptTemplate

prompt = (PromptTemplate.from_template("请讲一个关于{topic}的故事")
          + ",让我开心下" +
          "\n使用{language}语言"
          )

print(prompt.invoke({"topic": "狗", "language": "中文"}).to_string())
