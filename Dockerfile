FROM python:3.12-slim
WORKDIR /app
COPY requirements.txt .
RUN pip install --upgrade pip
RUN pip install --upgrade "setuptools>=78.1.1" "msgpack>=1.2.1"
RUN pip install -r requirements.txt
RUN pip install --upgrade "setuptools>=78.1.1" "msgpack>=1.2.1"
COPY . .
RUN useradd -m appuser
USER appuser
HEALTHCHECK --interval=30s --timeout=10s --start-period=5s --retries=3 \
  CMD python3 -c "import urllib.request; urllib.request.urlopen('http://localhost:5000/health')" || exit 1
CMD ["python3", "app.py"]
