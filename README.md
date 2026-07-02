SME Supply Chain Data Pipeline 🏭📊
Dự án Data Pipeline tự động hóa quy trình thu thập, làm sạch và trực quan hóa dữ liệu biến động giá nguyên vật liệu, phục vụ mục tiêu theo dõi chuỗi cung ứng và tối ưu hóa chi phí mua hàng cho các doanh nghiệp sản xuất (SME).

Tác giả: Sơn (Khoa học Máy tính - NEU)

Định hướng: Data Engineering / AI Application

🎯 Bài toán kinh doanh (Business Case)
Trong các doanh nghiệp sản xuất, đặc biệt tại các khu công nghiệp, việc theo dõi biến động giá nguyên vật liệu (thép, linh kiện, nhựa...) từ nhiều nguồn cung ứng B2B gặp nhiều khó khăn do dữ liệu phân mảnh, thiếu đồng nhất về cách gọi tên và đơn vị đo lường.

Dự án này cung cấp một giải pháp toàn diện:

Tự động hóa: Loại bỏ thao tác rà soát giá thủ công hàng ngày.

Chuẩn hóa dữ liệu với AI: Sử dụng AI Agent thay thế các quy tắc Hard-code phức tạp để tự động quy đổi tỷ giá, đơn vị và chuẩn hóa tên vật liệu về một Master Data duy nhất.

Trực quan hóa: Cung cấp Dashboard theo dõi xu hướng giá theo thời gian thực để phòng Mua hàng (Procurement) ra quyết định nhập nguyên liệu tối ưu.

⚙️ Kiến trúc hệ thống (Architecture)
Hệ thống được thiết kế theo mô hình 4 khối độc lập và được đóng gói hoàn toàn bằng Docker:

Data Ingestion (Python/BeautifulSoup): Thu thập dữ liệu báo giá dạng văn bản thô từ các website thị trường và nhà cung cấp.

Data Transformation (Gemini AI + Pydantic): AI Agent đóng vai trò phân tích ngữ cảnh, bóc tách thực thể (Entity Extraction), tính toán quy đổi tỷ giá (USD sang VND) và trả về định dạng JSON chuẩn mực.

Data Warehouse (PostgreSQL): Lưu trữ dữ liệu sạch theo mô hình Sơ đồ sao (Star Schema) với các bảng Chiều (Dim_Materials, Dim_Sources) và bảng Sự kiện (Fact_Material_Prices).

Data Visualization (Metabase): Kết nối trực tiếp với kho dữ liệu để render các biểu đồ xu hướng (Line Chart, Bar Chart).

🚀 Công nghệ sử dụng (Tech Stack)
Ngôn ngữ: Python 3.10

AI/LLM: Google GenAI (Gemini 2.5 Flash), Prompt Engineering

Database: PostgreSQL 15

BI Tool: Metabase

Infrastructure: Docker & Docker Compose

🛠️ Hướng dẫn cài đặt và khởi chạy (Quick Start)
1. Yêu cầu hệ thống
Cài đặt sẵn Docker Desktop.

Đã lấy API Key từ Google AI Studio.

2. Khởi tạo
Clone repository này về máy:

Bash
git clone https://github.com/your-username/sme_data_pipeline.git
cd sme_data_pipeline
Tạo file .env ở thư mục gốc và thêm API Key của bạn:

Plaintext
GEMINI_API_KEY=your_google_api_key_here
3. Chạy hệ thống (One-click Run)
Chỉ với một câu lệnh, Docker sẽ tự động đúc Image, cài đặt thư viện và khởi chạy toàn bộ 3 dịch vụ (Database, Python Pipeline, Metabase):

Bash
docker compose up --build -d
4. Kiểm tra dữ liệu
Trực quan hóa: Truy cập http://localhost:3000 (Metabase) để xem Dashboard.

Database: Truy cập PostgreSQL nội bộ qua cổng 5433 (User: admin, DB: material_prices_db).

🔮 Hướng phát triển (Future Scope)
Thiết lập Cronjob để hệ thống tự động chạy theo chu kỳ.

Xây dựng luồng tích hợp API để đẩy trực tiếp dữ liệu đã làm sạch lên hệ thống lưu trữ và quản lý Lark Base, phục vụ việc phân luồng dữ liệu trung gian giữa các phòng ban.

Mở rộng Master Data cho các nhóm thiết bị và sản phẩm chăm sóc sức khỏe.