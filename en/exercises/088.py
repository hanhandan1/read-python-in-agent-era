import asyncio
async def read():
    print("enter function")
    await asyncio.sleep(0)
    return "body"
job = read()
print("object created")
print(asyncio.run(job))
