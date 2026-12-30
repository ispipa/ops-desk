FROM python:3.14-slim

WORKDIR /app

COPY requirements.txt /app/
RUN pip install --no-cache-dir -r requirements.txt

COPY . /app/backend

ENV PYTHONPATH=/app

# Create non-root user
RUN useradd -m -u 1000 opsdesk && chown -R opsdesk:opsdesk /app
USER opsdesk

EXPOSE 8000

CMD ["uvicorn", "backend.main:app", "--host", "0.0.0.0", "--port", "8000", "--no-server-header"]
