##build stage1 

FROM python:3.12-slim AS Build

WORKDIR /app

RUN apt-get update && apt-get install -y gcc pkg-config default-libmysqlclient-dev && rm -rf /var/lib/apt/lists/*

COPY . .

RUN pip install flask mysqlclient

## BUILD STAGE2 

FROM python:3.12-slim


WORKDIR /app

COPY --from=Build /app /app

EXPOSE 5002

CMD ["python", "app.py"]
