FROM python:3.11-slim
WORKDIR /app

# copy app code
COPY requirements.txt .

# install requirements.txt
RUN pip install --no-cache-dir -r requirements.txt

COPY . .

# run flask app
CMD ["python", "app.py"]
