# 使用官方 Python 基础镜像
FROM python:3.10

# 设置工作目录
WORKDIR /app

# 将当前目录中的内容复制到容器的 /app 目录中
COPY . /app

# 安装应用程序所需的依赖项
RUN pip install --no-cache-dir -r requirements.txt

# 暴露容器的端口
EXPOSE 5001

# 在容器启动时运行应用程序
CMD ["python", "getuserlist.py"]