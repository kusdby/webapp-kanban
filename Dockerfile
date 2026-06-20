FROM python:3.12-alpine
LABEL maintainer="maskus"
LABEL description="KusDBY Personal Kanban Dashboard with API"

RUN pip install --no-cache-dir flask

WORKDIR /app
COPY app.py .
COPY index.html .

EXPOSE 80

ENV DB_PATH=/data/kanban.db

CMD ["python", "app.py"]
