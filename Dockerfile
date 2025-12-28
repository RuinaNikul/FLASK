FROM python:3.11-alpine

RUN apk add --no-cache gcc musl-dev postgresql-dev

RUN addgroup -g 1001 -S appgroup && adduser -u 1001 -S appuser -G appgroup

WORKDIR /app

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt  # Зависимости устанавливаются, кэш очищается --no-cache-dir

COPY . .

RUN mkdir -p /app/static && chown -R appuser:appgroup /app

USER appuser

EXPOSE 5000

CMD ["python", "app.py"]
