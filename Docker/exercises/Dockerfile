FROM python:3.12-slim
RUN apt-get update && apt-get install -y gcc pkg-config default-libmysqlclient-dev && rm -rf /var/lib/apt/lists/*
WORKDIR /app
COPY . .
RUN pip install flask mysqlclient
EXPOSE 5002
CMD ["python", "app.py"]

