# 使用Python官方镜像作为基础镜像
FROM python:3.9-slim

# 设置工作目录
WORKDIR /app

# 设置镜像元数据
LABEL maintainer="Fault Tolerance Test"
LABEL description="Flask应用数据库容错性测试环境"

# 设置时区（可选）
RUN ln -sf /usr/share/zoneinfo/Asia/Shanghai /etc/localtime && echo 'Asia/Shanghai' > /etc/timezone

# 安装系统依赖
RUN apt-get update && apt-get install -y --no-install-recommends \
    gcc \
    libc6-dev \
    && rm -rf /var/lib/apt/lists/*

# 复制requirements.txt到容器中
COPY requirements.txt .

# 安装Python依赖
RUN pip install --no-cache-dir -r requirements.txt

# 复制应用代码到容器中
COPY db_payment_app.py .
COPY test_db_fault_tolerance.py .

# 创建数据目录用于SQLite数据库
RUN mkdir -p /app/data

# 设置环境变量
ENV PYTHONUNBUFFERED=1
ENV FLASK_ENV=development
ENV DATABASE_PATH=/app/data/payments.db

# 暴露Flask应用端口
EXPOSE 5000

# 启动命令
CMD ["python", "db_payment_app.py"]