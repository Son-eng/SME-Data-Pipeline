import os
import json
from google import genai
from google.genai import types
from pydantic import BaseModel, Field
from dotenv import load_dotenv

# 1. Định nghĩa "Khuôn đúc" dữ liệu bằng Pydantic


class MaterialPrice(BaseModel):
    standard_name: str = Field(
        description="Tên chuẩn: 'Thép HRC Phi 6', 'Thép HRC Phi 8', 'Hạt nhựa PVC', 'Hạt nhựa PP'")
    category: str = Field(description="Danh mục: 'Kim loại' hoặc 'Nhựa'")
    clean_price_vnd_per_kg: float = Field(
        description="Giá quy đổi ra VNĐ cho 1 KG")
    record_date: str = Field(
        description="Ngày áp dụng giá, định dạng YYYY-MM-DD")
    source_name: str = Field(
        description="Tên nguồn: 'Thị Trường Sắt Thép B2B' hoặc 'Bản Tin Hạt Nhựa VN'")


class ExtractionResult(BaseModel):
    items: list[MaterialPrice]


def setup_ai_agent(api_key: str):
    return genai.Client(api_key=api_key)


def clean_data_with_agent(client, raw_text: str):
    prompt = f"""
    Bạn là một kỹ sư Data xuất sắc tại một công ty sản xuất SME.
    Nhiệm vụ của bạn là đọc bản tin thị trường lộn xộn dưới đây và trích xuất thông tin giá cả.
    
    Quy tắc xử lý bắt buộc:
    1. Tỷ giá: 1 USD = 25,000 VND.
    2. Đơn vị: BẮT BUỘC quy đổi mọi giá trị về "VND trên 1 KG" (clean_price_vnd_per_kg). 
       (Ví dụ: 15.200.000 VND/tấn -> 15200; 1100 USD/tấn -> 1100 * 25000 / 1000 = 27500).
    3. Trả về đúng cấu trúc JSON, không kèm giải thích.
    
    Dữ liệu thô cần xử lý:
    {raw_text}
    """

    print("AI Agent đang đọc và phân tích dữ liệu...")

    response = client.models.generate_content(
        model='gemini-2.5-flash',
        contents=prompt,
        config=types.GenerateContentConfig(
            response_mime_type="application/json",
            response_schema=ExtractionResult,
        ),
    )

    return json.loads(response.text)


# 4. Chạy thử nghiệm
if __name__ == "__main__":
    load_dotenv()

    API_KEY = os.getenv("GEMINI_API_KEY")

    if not API_KEY:
        raise ValueError(
            "Không tìm thấy GEMINI_API_KEY! Hãy kiểm tra lại file .env")

    messy_data = """
    Nguồn 1: Cập nhật: 27/06/2026. Thị trường hôm nay ghi nhận giá Thép cuộn phi 6 tăng nhẹ, 
    hiện ở mức 15.200.000 VND/tấn. Trong khi đó, Thép HRC Phi 8 giữ giá 15.800.000 đồng mỗi tấn. (Nguồn: Thị Trường Sắt Thép B2B)
    
    Nguồn 2: Ngày áp dụng: 2026-06-27. Hạt nhựa PVC: Đạt mức 1,050 USD/ton trong phiên sáng nay. 
    Hat nhua PP (loại cán màng): Dao động quanh mốc 1.100 USD/tấn. (Nguồn: Bản Tin Hạt Nhựa VN)
    """

    try:
        agent_client = setup_ai_agent(API_KEY)
        clean_json = clean_data_with_agent(agent_client, messy_data)

        print("\n AI LÀM SẠCH VÀ CHUẨN HÓA:")
        print(json.dumps(clean_json, indent=4, ensure_ascii=False))

    except Exception as e:
        print(f"Lỗi: {e}")
