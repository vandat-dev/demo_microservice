FROM python:3.10-slim
WORKDIR /app

# Cài đặt thư viện của riêng Service A
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Chép code của Service A
COPY . .

# Port sẽ được chỉ định trong docker-compose
EXPOSE 8000