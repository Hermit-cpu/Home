from langchain_chroma import Chroma

import config_data as config


class VectorStoreService(object):

    def __init__(self, embedding):

        self.embedding = embedding

        self.chroma = Chroma(

            persist_directory=config.persist_directory,
            embedding_function=self.embedding,
            collection_name=config.collection_name,

        )

    def similar_search(self):
        # 获取检索器
        return self.chroma.as_retriever(search_kwargs={"k": config.search_kwarg})
