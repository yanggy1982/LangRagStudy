# -*- coding:utf-8 -*-

"""
***********************************************************************

@author  : yangguangyuan
@file    : dir_loader.py
@time    : 2026/1/20 15:45
@desc    : 目录加载
-----------------------------------------------------------------------
"""

from langchain_community.document_loaders import DirectoryLoader, TextLoader

if __name__ == '__main__':
    print("dir_loader...")

    # 加载目录下所有文本文件
    loader = DirectoryLoader(
        "/Users/yangguangyuan/QuantLib/docs/文学作品/散文/朱自清",
        glob="**/*.txt",
        loader_cls=TextLoader
    )
    documents = loader.load()

    print(f"加载了 {len(documents)} 个文档")
    for doc in documents[:2]:
        print(f"内容: {doc.page_content[:100]}...")
        print(f"元数据: {doc.metadata}")

