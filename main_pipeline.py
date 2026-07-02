import os
import psycopg2
from dotenv import load_dotenv

# Import các hàm từ 2 file bạn đã viết ở các giai đoạn trước
from scraper import run_scraper
from ai_agent import setup_ai_agent, clean_data_with_agent


def connect_db():
    """Tạo kết nối tới PostgreSQL (Thích ứng cả chạy ngoài và chạy trong Docker)"""
    return psycopg2.connect(
        host=os.getenv("DB_HOST", "localhost"), # Mặc định là localhost nếu chạy trên VS Code
        port=os.getenv("DB_PORT", "5433"),      # Mặc định là 5433 nếu chạy trên VS Code
        dbname="material_prices_db",
        user="admin",
        password="secretpassword"
    )


def run_pipeline():
    load_dotenv()
    API_KEY = os.getenv("GEMINI_API_KEY")

    print("\n[BƯỚC 1] BẮT ĐẦU CÀO DỮ LIỆU THÔ...")
    raw_payload = run_scraper()

    # Gom nội dung thô lại thành một chuỗi văn bản dài để đưa cho AI
    messy_text = f"""
    Dữ liệu 1: {raw_payload['source_1']['text']} (Cập nhật: {raw_payload['source_1']['date']})
    Dữ liệu 2: {raw_payload['source_2']['text']}
    """

    print("\n[BƯỚC 2] AI AGENT ĐANG LÀM SẠCH VÀ CHUẨN HÓA...")
    agent_client = setup_ai_agent(API_KEY)
    clean_json = clean_data_with_agent(agent_client, messy_text)

    print("\n[BƯỚC 3] ĐANG ĐẨY DỮ LIỆU SẠCH VÀO DATA WAREHOUSE...")
    conn = connect_db()
    cursor = conn.cursor()

    # Duyệt qua từng bản ghi AI trả về
    inserted_count = 0
    for item in clean_json['items']:
        try:
            # 1. Tìm ID của Vật liệu từ bảng Dim_Materials
            cursor.execute(
                "SELECT material_id FROM Dim_Materials WHERE standard_name = %s", (item['standard_name'],))
            mat_res = cursor.fetchone()
            if not mat_res:
                print(
                    f"Bỏ qua: Không tìm thấy vật liệu '{item['standard_name']}' trong từ điển chuẩn.")
                continue
            material_id = mat_res[0]

            # 2. Tìm ID của Nguồn cào từ bảng Dim_Sources
            cursor.execute(
                "SELECT source_id FROM Dim_Sources WHERE source_name = %s", (item['source_name'],))
            src_res = cursor.fetchone()
            if not src_res:
                print(
                    f"Bỏ qua: Không tìm thấy nguồn '{item['source_name']}' trong từ điển chuẩn.")
                continue
            source_id = src_res[0]

            # 3. Đẩy dữ liệu vào bảng Sự kiện (Fact)
            cursor.execute("""
                INSERT INTO Fact_Material_Prices 
                (material_id, source_id, raw_price_text, clean_price_vnd_per_kg, record_date)
                VALUES (%s, %s, %s, %s, %s)
            """, (
                material_id,
                source_id,
                "Đã xử lý tự động qua AI Agent",  # Log lại nguồn gốc
                item['clean_price_vnd_per_kg'],
                item['record_date']
            ))
            inserted_count += 1
            print(f" -> Đã lưu thành công giá của: {item['standard_name']}")

        except Exception as db_err:
            print(f"Lỗi khi lưu DB: {db_err}")
            conn.rollback()  # Hủy thay đổi nếu có lỗi

    # Lưu toàn bộ thao tác vào database và đóng kết nối
    conn.commit()
    cursor.close()
    conn.close()

    print(
        f"\n✅ PIPELINE HOÀN TẤT! Đã đẩy thành công {inserted_count} bản ghi vào Data Warehouse.")


if __name__ == "__main__":
    run_pipeline()
