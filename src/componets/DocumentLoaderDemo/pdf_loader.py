# -*- coding:utf-8 -*-

"""
***********************************************************************

@author  : yangguangyuan
@file    : PdfLoader.py
@time    : 2026/1/19 17:30
@desc    : PDF加载器
-----------------------------------------------------------------------
"""

from langchain_community.document_loaders import PyPDFLoader

if __name__ == '__main__':
    print("PdfLoader...")
    # 创建pdfloader
    loader = PyPDFLoader("/Users/yangguangyuan/QuantLib/docs/文学作品/古典文学/四大名著/红楼梦++(曹雪芹,+高鹗,+程伟元)+(人民文学出版社).pdf")
    # 加载pdf
    docs = loader.load()
    for doc in docs:
        print(doc)
