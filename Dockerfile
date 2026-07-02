# Sử dụng hệ điều hành Linux siêu nhẹ có sẵn Python 3.10
FROM python:3.10-slim

# Đặt thư mục làm việc mặc định trong container là /app
WORKDIR /app

# Copy file danh sách thư viện vào trước và cài đặt
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copy toàn bộ code từ máy tính của bạn vào container
COPY . .

# Lệnh sẽ được thực thi khi Container khởi chạy
CMD ["python", "main_pipeline.py"]