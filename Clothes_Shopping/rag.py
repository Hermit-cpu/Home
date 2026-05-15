from langchain_community.chat_models import ChatTongyi
from langchain_core.documents import Document
from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.runnables import RunnablePassthrough

from vector_stores import VectorStoreService

import config_data as config


class RadService(object):

    def __init__(self):
        self.vector_store = VectorStoreService(embedding=config.embedding_function)

        self.chat_model = ChatTongyi(model=config.chat_model, api_key=config.api_key)

        self.prompt_template = ChatPromptTemplate(

            [
                (
                    "system","请以我提供的资料为主，简洁和专业的回答用户的问题，参考资料：{context}。"
                ),
                (
                    "user","请回答用户提问{input}"
                )
            ]

        )

        self.chain = self.get_chain()







    def get_chain(self):

        retriever=self.vector_store.similar_search()

        def format_fac(docs: list[Document]):

            if not docs:
                return "无相关参考资料"
            s = ""
            for doc in docs:
                s += f"资料：{doc.page_content}\n元数据：{doc.metadata}\n\n"

            return s

        chain= (
            {
                "input": RunnablePassthrough(),
                "context": retriever | format_fac
            } | self.prompt_template | self.chat_model |StrOutputParser()
        )
        return chain

if __name__ == '__main__':
    rad=RadService().get_chain().invoke("我身高180cm，尺码推荐")
    print(rad)