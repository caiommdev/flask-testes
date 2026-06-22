FROM python:3.14-slim

WORKDIR /app

# psycopg2-binary already bundles libpq — no system deps needed
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY . .

COPY entrypoint.sh /entrypoint.sh
RUN chmod +x /entrypoint.sh

ENV FLASK_APP=wsgi.py

EXPOSE 5000

ENTRYPOINT ["/entrypoint.sh"]
