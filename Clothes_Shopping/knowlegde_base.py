"""
知识库
"""
import os

from langchain_chroma import Chroma
from langchain_text_splitters import RecursiveCharacterTextSplitter
from datetime import datetime

import config_data as config
import hashlib



# 检查知识库的md5是否存在，避免重复保存
def check_md5(md5_str: str):
    if not os.path.exists(config.md5_path):
        open(config.md5_path, 'w', encoding='utf-8').close()
        return False
    else:
        with open(config.md5_path, 'r', encoding='utf-8') as f:
            md5_list = f.readlines()
            for md5 in md5_list:
                if md5.strip() == md5_str:
                    return True
        return  False

# 将md5保存到文件
def save_md5(md5_str: str):
    with open(config.md5_path, 'a', encoding='utf-8') as f:
        f.write(md5_str + '\n')


# 将字符串转为md5
def get_string_md5(str: str, encoding='utf-8'):
    str_byte=str.encode(encoding)
    md5 = hashlib.md5()
    md5.update(str_byte)
    return md5.hexdigest()



class KnowledgeBaseService(object):

    def __init__(self):
        os.makedirs(config.persist_directory, exist_ok=True)

        self.chroma=Chroma(
            collection_name=config.collection_name,
            embedding_function=config.embedding_function,
            persist_directory=config.persist_directory,

        )
        self.spliter=RecursiveCharacterTextSplitter(
            chunk_size=config.chunk_size,
            chunk_overlap=config.chunk_overlap,
            separators=config.separators,
            length_function=len
        )

    def upload_by_str(self,data: str,file_name):
        """将字符串进行向量化，存到向量数据库"""

        md5_hex=get_string_md5(data)

        if check_md5(md5_hex):
            return "相关数据已存在！"

        if len( data)> config.chunk_size:
            texts: list[str]=self.spliter.split_text(data)
        else:
            texts=[data]

        metadata={
            "Source":file_name,
            "Create_time":datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        }

        self.chroma.add_texts(
            texts,
            metadatas=[metadata for _ in texts]
        )

        save_md5(md5_hex)

        return "上传成功！"

if __name__ == '__main__':
    kbs=KnowledgeBaseService()
    r=kbs.upload_by_str("这是一个测试数据", "test.txt")
    print(r)






