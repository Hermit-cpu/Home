from langchain_community.embeddings import DashScopeEmbeddings

# md5保存路径
md5_path="./md5.txt"

# 向量数据库名字
collection_name="clothes_collection"

api_key= "sk-22fb7c294b7141bebf01cd6e82d72654"

# 向量模型
embedding_function=DashScopeEmbeddings(model="text-embedding-v4",dashscope_api_key=api_key)

# 向量数据库保存路径
persist_directory="./chroma_db"

# 文件分块大小
chunk_size=500

# 文件分块允许重叠大小
chunk_overlap=100

# 文件分块分隔符
separators=["\n", "。", "？", "！", "，","\n\n",".",",","，"]

# 相似度搜索参数
search_kwarg= 2

# 聊天模型
chat_model="qwen-max"
