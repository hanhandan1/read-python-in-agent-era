import asyncio
async def read():
    print("进入函数")
    await asyncio.sleep(0)
    return "正文"
job = read()
print("拿到对象")
print(asyncio.run(job))
