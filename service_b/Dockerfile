FROM python:3.10-slim
WORKDIR /app

# Cài đặt thư viện của riêng Service B
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Chép code của Service B
COPY . .

EXPOSE 8001