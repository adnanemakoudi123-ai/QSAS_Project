import streamlit as st
import os
import sys
import pandas as pd
import numpy as np
import networkx as nx
import math
import zlib
import zipfile
import spacy
from io import BytesIO
from collections import Counter, defaultdict
from spacy import displacy
import spacy_streamlit

# ==========================================
# 0. 页面配置
# ==========================================
st.set_page_config(
    page_title="QSAS: Quantitative Syntax Analysis System", 
    layout="wide", 
    page_icon="🌍"
)

# ==========================================
# 1. 核心逻辑：稳健的模型加载
# ==========================================
@st.cache_resource
def load_nlp_model(model_name):
    """
    终极模型加载方案：
    在 Streamlit Cloud 环境中，模型会通过 requirements.txt 预装，
    因此直接 spacy.load 即可。
    """
    try:
        return spacy.load(model_name)
    except Exception as e:
        st.error(f"模型 {model_name} 加载失败。请检查 requirements.txt 是否包含该模型链接。")
        st.stop()

# --- 依存关系映射表 ---
DEP_CN_MAP = {
    "nsubj": "主语", "obj": "宾语", "iobj": "间接宾语", "root": "核心词", 
    "advmod": "状语", "amod": "形容词修饰", "nmod": "名词修饰", "punct": "标点"
    # ... (其他映射保持不变)
}

# (此处保留你原有的 QSAS_Engine 类代码，逻辑无需大改)
class QSAS_Engine:
    # ... [此处粘贴你原来的类定义代码] ...
    pass

# ==========================================
# 2. 主界面
# ==========================================
def main():
    st.markdown("<h1 style='text-align: center;'>QSAS 多语言计量句法分析系统</h1>", unsafe_allow_html=True)

    with st.sidebar:
        st.header("⚙️ 配置")
        lang_choice = st.selectbox(
            "选择语言", 
            ["中文 (Chinese)", "English (英语)", "Français (法语)", "Deutsch (德语)", "Português (葡萄牙语)"]
        )
        model_map = {
            "中文 (Chinese)": "zh_core_web_sm",
            "English (英语)": "en_core_web_sm",
            "Français (法语)": "fr_core_news_sm",
            "Deutsch (德语)": "de_core_news_sm",
            "Português (葡萄牙语)": "pt_core_news_sm"
        }
        model_name = model_map[lang_choice]
        
        # 直接加载，不再使用 subprocess 下载，确保部署稳健
        nlp = load_nlp_model(model_name)
        st.success(f"✅ 已就绪: {model_name}")

    txt = st.text_area("📄 输入语料:", height=150)
    
    if st.button("🚀 开始分析", type="primary"):
        if txt.strip():
            with st.spinner("分析中..."):
                engine = QSAS_Engine(nlp(txt), txt, model_name[:2])
                st.session_state.engine = engine
                st.session_state.analyzed = True
        else:
            st.warning("内容不能为空")

    # ... [此处粘贴你原来的结果展示 Tab 逻辑] ...

if __name__ == "__main__":
    main()