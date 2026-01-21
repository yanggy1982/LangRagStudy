# -*- coding:utf-8 -*-

"""
***********************************************************************

@author  : yangguangyuan
@file    : simple.py
@time    : 2026/1/21 14:16
@desc    : 使用chainlit制作的一个简单的前端
-----------------------------------------------------------------------
"""
import asyncio

import chainlit as cl

@cl.step(type="tool")
async def tool():
    # 模拟工具操作
    await cl.sleep(2)
    return "工具返回的响应！"

@cl.on_message  # 当用户在 UI 中输入消息时，此函数将被调用
async def main(message: cl.Message):
    """
    当用户在 UI 中输入消息时，此函数将被调用。
    它会先发送工具的中间响应，然后发送最终答案。

    参数:
        message: 用户的消息。

    返回:
        无。
    """

    # 调用工具
    tool_res = await tool()

    await cl.Message(content=tool_res).send()

if __name__ == '__main__':
    print("simple...")
    asyncio.run(main())
