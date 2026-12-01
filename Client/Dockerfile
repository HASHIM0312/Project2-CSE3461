FROM python:3.12-slim

WORKDIR /app

COPY client.py .

CMD ["python", "-u", "client.py", "http://proxy:8080/data"]