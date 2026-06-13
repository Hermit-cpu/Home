"""
基于Streamlit完成WEB网页文件上传服务
"""
import streamlit as st

from knowlegde_base import KnowledgeBaseService

#添加网页标题
st.title("知识库更新服务")

up_file=st.file_uploader(
    "请上传TXT文件",
    type=['txt'],
    accept_multiple_files=False
)


if "service" not in st.session_state:
    st.session_state["service"]=KnowledgeBaseService()

if up_file is not None:
    # 提取文件信息
    file_name=up_file.name
    file_type=up_file.type
    file_size=up_file.size / 1024 # KB

    st.subheader(f"文件名：{file_name}")
    st.write(f"格式：{file_type} | 大小：{file_size:.2f}KB")
    text=up_file.getvalue().decode("utf-8")

    result=st.session_state["service"].upload_by_str(text,file_name)

    st.write(result)



