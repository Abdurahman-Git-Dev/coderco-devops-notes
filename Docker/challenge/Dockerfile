FROM python:3.12-slim AS build
WORKDIR /challenge
COPY . .
RUN pip install --prefix=/install flask redis

FROM python:3.12-slim
WORKDIR /challenge
EXPOSE 5001
COPY --from=build /install /usr/local
COPY --from=build /challenge /challenge
CMD ["python", "challenge.py"]