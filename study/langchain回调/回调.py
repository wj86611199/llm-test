from typing import Any, Optional, Union
from uuid import UUID

import dotenv
from langchain_core.callbacks import BaseCallbackHandler
from langchain_core.messages import BaseMessage
from langchain_core.output_parsers import StrOutputParser
from langchain_core.outputs import GenerationChunk, ChatGenerationChunk
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.runnables import RunnablePassthrough
from langchain_deepseek import ChatDeepSeek

dotenv.load_dotenv();


class LLMOpsCallbackHandler(BaseCallbackHandler):
    """自定义回调"""

    def on_chat_model_start(
            self,
            serialized: dict[str, Any],
            messages: list[list[BaseMessage]],
            *,
            run_id: UUID,
            parent_run_id: Optional[UUID] = None,
            tags: Optional[list[str]] = None,
            metadata: Optional[dict[str, Any]] = None,
            **kwargs: Any,
    ) -> Any:
        print("聊天模型开始执行了")
        print("serialized", serialized)
        print("message", messages)

    def on_llm_new_token(
            self,
            token: str,
            *,
            chunk: Optional[Union[GenerationChunk, ChatGenerationChunk]] = None,
            run_id: UUID,
            parent_run_id: Optional[UUID] = None,
            **kwargs: Any,
    ) -> Any:
        print("token生成了", token)


prompt = ChatPromptTemplate.from_template("{query}")
llm = ChatDeepSeek(model_name="deepseek-chat")
parser = StrOutputParser()
chain = {"query": RunnablePassthrough()} | prompt | llm | parser
response = chain.stream({"query": "你好，你是谁"},
                        config={"callbacks": [LLMOpsCallbackHandler()]})
for chunk in response:
    print(chunk)
    pass
