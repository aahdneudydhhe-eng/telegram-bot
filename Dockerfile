FROM python:3.13-alpine

WORKDIR /app
COPY bot.py ./

ENV PYTHONUNBUFFERED=1
CMD ["python", "bot.py"]
