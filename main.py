from fastapi import FastAPI

# 创建一个FastApi实例, app是fastapi的实例名
app = FastAPI()


@app.get("/")
async def root():
    return {"message": "Hello World7"}


@app.get("/hello/{name}")
async def say_hello(name: str):
    return {"message": f"Hello {name}"}

# Python的装饰器模式
# app：fastapi的实例名称
# get：请求方式
# (): 请求路径
@app.get("/user/info")
async def study():
    return {"msg": "我正在学习FastApi框架"}

# 路径参数
@app.get("/user/info/{id}")
async def getUserInfoById(id: int):
    return {"id": id,
            "Name": f"我是{id}号, 名字叫Rel"}