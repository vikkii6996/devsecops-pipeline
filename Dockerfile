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
CMD ["python3", "app.py"]
