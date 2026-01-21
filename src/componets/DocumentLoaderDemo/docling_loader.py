# -*- coding:utf-8 -*-

"""
***********************************************************************

@author  : yangguangyuan
@file    : docling_loader.py
@time    : 2026/1/20 13:55
@desc    : Docling组件文件加载
-----------------------------------------------------------------------
"""

from langchain_docling import DoclingLoader

if __name__ == '__main__':
    print("docling_loader...")

    loader = DoclingLoader(file_path="/Users/yangguangyuan/QuantLib/docs/文学作品/古典文学/四大名著/红楼梦++(曹雪芹,+高鹗,+程伟元)+(人民文学出版社).pdf")
    docs = loader.load()
    for doc in docs:
        print(doc)
        print("=" * 10)
