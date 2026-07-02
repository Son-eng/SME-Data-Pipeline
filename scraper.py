import time
from bs4 import BeautifulSoup

# Giả lập hàm tải nội dung từ nguồn 1 (Trang Sắt Thép B2B)
def fetch_iron_market_mock():
    return """
    <html>
        <body>
            <div class="news-item">
                <h3>Bản tin thép ngày hôm nay</h3>
                <p class="content">Thị trường hôm nay ghi nhận giá Thép cuộn phi 6 tăng nhẹ, hiện ở mức 15.200.000 VND/tấn. Trong khi đó, Thép HRC Phi 8 giữ giá 15.800.000 đồng mỗi tấn.</p>
                <span class="date">Cập nhật: 27/06/2026</span>
            </div>
        </body>
    </html>
    """

# Giả lập hàm tải nội dung từ nguồn 2 (Trang Tin Tức Hạt Nhựa VN)
def fetch_plastic_market_mock():
    return """
    <html>
        <body>
            <div class="price-table">
                <h2>Giá nhựa ngoại nhập</h2>
                <ul>
                    <li>Hạt nhựa PVC: Đạt mức 1,050 USD/ton trong phiên sáng nay.</li>
                    <li>Hat nhua PP (loại cán màng): Dao động quanh mốc 1.100 USD/tấn.</li>
                </ul>
                <p>Ngày áp dụng: 2026-06-27</p>
            </div>
        </body>
    </html>
    """

def run_scraper():
    print("--- Bắt đầu tiến trình cào dữ liệu thô ---")
    
    # 1. Cào nguồn 1
    html_source_1 = fetch_iron_market_mock()
    soup_1 = BeautifulSoup(html_source_1, 'html.parser')
    # Bóc tách lấy toàn bộ đoạn văn bản chứa giá
    raw_text_1 = soup_1.find('p', class_='content').text
    date_1 = soup_1.find('span', class_='date').text
    
    print(font_green("[Nguồn 1] Cào thành công!"))
    print(f"Dữ liệu thô: {raw_text_1} ({date_1})")
    
    print("-" * 40)
    time.sleep(1) # Nghỉ 1 giây giả lập tiến trình mạng
    
    # 2. Cào nguồn 2
    html_source_2 = fetch_plastic_market_mock()
    soup_2 = BeautifulSoup(html_source_2, 'html.parser')
    # Bóc tách lấy danh sách text
    raw_text_2 = soup_2.find('div', class_='price-table').text.strip()
    
    print(font_green("[Nguồn 2] Cào thành công!"))
    print(f"Dữ liệu thô:\n{raw_text_2}")
    
    # Gom cụm dữ liệu thô lại để chuẩn bị ném cho AI xử lý ở bước sau
    payload = {
        "source_1": {"text": raw_text_1, "date": date_1},
        "source_2": {"text": raw_text_2}
    }
    return payload

def font_green(text):
    return f"\033[92m{text}\033[0m"

if __name__ == "__main__":
    data = run_scraper()