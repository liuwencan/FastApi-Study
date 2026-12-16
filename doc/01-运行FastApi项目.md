方式一：终端运行
1. 使用uvicorn命令运行
```angular2html
uvicorn main:app --reload
```
- main: app实例所在的py文件
- app：fastapi实例的名称
- --reload：启动热更新，修改代码后会自动重启服务

2. fastapi命令直接运行
```angular2html
fastapi dev
```

运行效果如下图:
![img.png](images/项目启动效果.png)

打开以下的网址：http://127.0.0.1:8000/docs 可以访问接口文档，直接在上面发起请求测试


方式二：通过Pycharm运行
![img.png](images/img.png)