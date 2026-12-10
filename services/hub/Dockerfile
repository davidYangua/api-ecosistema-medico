FROM python:3.11-slim

WORKDIR /app

ENV PYTHONDONTWRITEBYTECODE=1
ENV PYTHONUNBUFFERED=1
ENV PYTHONPATH=/app/services/hub

COPY services/hub/requirements.txt /tmp/requirements.txt
RUN pip install --no-cache-dir -r /tmp/requirements.txt

COPY services/hub /app/services/hub
COPY packages/contratos /app/packages/contratos

EXPOSE 8000

CMD ["uvicorn", "api.mock_app:app", "--host", "0.0.0.0", "--port", "8000"]