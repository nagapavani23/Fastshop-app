FROM python:3.11-slim

WORKDIR /app

COPY main.py .
RUN pip install fastapi uvicorn

# Create the data directory for SQLite DB
RUN mkdir /data
ENV DB_PATH=/data/sqlite.db

CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8000"]
