FROM python:3.11-slim

WORKDIR /app

COPY requirements.txt .

RUN pip install --no-cache-dir -r requirements.txt

COPY test_books.py .

RUN mkdir -p reports

CMD ["pytest", "-v", "--junitxml=reports/report.xml"]
