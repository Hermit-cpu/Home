# Clothes_Shopping — 服装购物智能客服助手

基于 **RAG（检索增强生成）** 架构的服装购物智能客服系统，支持知识库管理与智能问答两大核心功能。系统通过向量数据库存储服装领域知识（尺码推荐、洗涤养护、颜色选择等），结合大语言模型为用户提供专业、准确的服装购物咨询服务。

## 项目架构

```
Clothes_Shopping/
├── data/                   # 知识库原始数据（TXT 格式）
│   ├── 尺码推荐.txt         # 身高体重与尺码对照推荐
│   ├── 洗涤养护.txt         # 各季节、各材质服装洗涤与养护指南
│   └── 颜色选择.txt         # 肤色、场景、体型与颜色搭配建议
├── chroma_db/              # ChromaDB 向量数据库持久化存储目录
├── chat_history/           # 聊天历史记录目录
├── config_data.py          # 全局配置文件（API Key、模型参数、分块策略等）
├── knowlegde_base.py       # 知识库服务 — 文本分块、MD5 去重、向量化入库
├── vector_stores.py        # 向量数据库服务 — ChromaDB 初始化与相似度检索
├── rag.py                  # RAG 问答服务 — 构建检索增强生成链
├── app_file_update.py      # Streamlit Web 应用 — 知识库文件上传界面
├── app_qa.py               # 问答应用入口（待完善）
├── file_history_store.py   # 文件历史记录存储（待完善）
└── md5.txt                 # 已入库文件的 MD5 校验记录
```

## 技术栈

| 组件         | 技术选型                                   |
| ------------ | ------------------------------------------ |
| LLM 框架     | [LangChain](https://www.langchain.com/)    |
| 大语言模型   | 阿里通义千问（`qwen-max`）                 |
| Embedding    | 阿里 DashScope（`text-embedding-v4`）      |
| 向量数据库   | [ChromaDB](https://www.trychroma.com/)     |
| Web 框架     | [Streamlit](https://streamlit.io/)         |
| 文本分块     | LangChain `RecursiveCharacterTextSplitter` |

## 核心模块说明

### 1. 配置管理（`config_data.py`）

集中管理所有配置参数，包括：

- API Key 与模型选择（通义千问 `qwen-max`）
- Embedding 模型（DashScope `text-embedding-v4`）
- 向量数据库路径与集合名称
- 文本分块参数（块大小 500、重叠 100、中文分隔符）
- 相似度检索参数（返回 Top-K = 2）

### 2. 知识库服务（`knowlegde_base.py`）

负责将文本数据向量化并存入 ChromaDB：

- **文本分块**：使用 `RecursiveCharacterTextSplitter` 按中文分隔符递归切分
- **MD5 去重**：对上传内容进行 MD5 校验，避免重复入库
- **元数据记录**：为每个文档块附加来源文件名和创建时间

### 3. 向量数据库服务（`vector_stores.py`）

封装 ChromaDB 操作：

- 初始化向量数据库连接
- 提供相似度检索接口（返回 Top-K 相关文档）

### 4. RAG 问答服务（`rag.py`）

构建完整的检索增强生成链：

1. 用户提问 → 向量数据库相似度检索
2. 检索结果格式化 → 注入 System Prompt 作为参考资料
3. 通义千问大模型 → 基于参考资料生成专业回答

### 5. 知识库上传 Web 应用（`app_file_update.py`）

基于 Streamlit 的文件上传界面：

- 支持上传 TXT 格式文件
- 展示文件信息（名称、格式、大小）
- 自动调用知识库服务完成向量化入库

## 快速开始

### 环境依赖

```bash
pip install langchain langchain-community langchain-chroma langchain-text-splitters
pip install dashscope chromadb streamlit
```

### 启动知识库上传服务

```bash
cd Clothes_Shopping
streamlit run app_file_update.py
```

浏览器将自动打开 `http://localhost:8501`，可在页面上上传 TXT 知识文件。

### 运行 RAG 问答

```python
from rag import RadService

rag = RadService()
chain = rag.get_chain()

# 示例提问
answer = chain.invoke("我身高180cm，尺码推荐")
print(answer)
```

## 知识库数据

项目内置了三个领域的服装知识数据：

- **尺码推荐**：根据身高和体重推荐合适的服装尺码（S ~ 5XL）
- **洗涤养护**：涵盖春夏秋冬四季、多种面料材质（棉、真丝、羊毛、羽绒等）的洗涤与养护指南
- **颜色选择**：基于肤色、场景、体型和季节的服装颜色搭配建议

## 工作流程

```
用户上传 TXT 文件
       ↓
  MD5 去重校验
       ↓
  文本分块（500字/块，100字重叠）
       ↓
  DashScope Embedding 向量化
       ↓
  存入 ChromaDB 向量数据库
       ↓
  用户提问 → 相似度检索 → 检索结果 + 问题 → 通义千问生成回答
```
