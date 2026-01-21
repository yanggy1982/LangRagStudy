# -*- coding:utf-8 -*-

"""
***********************************************************************

@author  : yangguangyuan
@file    : web_loader.py
@time    : 2026/1/20 16:25
@desc    : 网页加载器
-----------------------------------------------------------------------
"""

from langchain_community.document_loaders import WebBaseLoader

if __name__ == '__main__':
    print("web_loader...")

    loader = WebBaseLoader("https://example.com")
    docs = loader.load()

    for doc in docs:
        print(doc)
        print("=" * 10)
