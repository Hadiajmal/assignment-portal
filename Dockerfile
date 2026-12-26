FROM python:3.12-slim

WORKDIR /app
ENV PYTHONDONTWRITEBYTECODE=1 PYTHONUNBUFFERED=1 PORT=5000 DATA_DIR=/data

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY . .

# run as a normal user; a new named volume copies this folder's ownership
RUN useradd --create-home portal && mkdir /data && chown portal /data
USER portal

EXPOSE 5000
STOPSIGNAL SIGINT
CMD ["python", "app.py"]
