from fastapi import FastAPI, HTTPException

app = FastAPI()

# Danh sách dữ liệu mẫu
products = [
    {"id": 1, "name": "Laptop Dell", "price": 15000000},
    {"id": 2, "name": "Chuột Logitech", "price": 350000},
    {"id": 3, "name": "Bàn phím cơ", "price": 1200000}
]

"""
=============================================================================
PHẦN 1: PHÂN TÍCH LỖI (ĐÃ ĐƯỢC ĐƯA VÀO CODE)
- Nguyên nhân lỗi 404 Not Found: 
  Đường dẫn cũ @app.get("/products/product_id") thiếu cặp dấu ngoặc nhọn {}.
  FastAPI sẽ hiểu "product_id" là một chuỗi cố định (hardcoded), chứ không phải biến.
  Vì vậy, khi frontend gọi /products/1, FastAPI không tìm thấy route nào trùng khớp.

- Cách khắc phục:
  Bọc tên biến trong dấu ngoặc nhọn thành "/products/{product_id}".
  Đảm bảo tên biến trong ngoặc nhọn trùng khớp với tên tham số của hàm xử lý.
=============================================================================
"""

# ĐÃ SỬA: Thay thế "/products/product_id" thành "/products/{product_id}"
@app.get("/products/{product_id}")
def get_product_detail(product_id: int):
    """
    Hàm lấy chi tiết sản phẩm theo ID truyền vào từ URL.
    FastAPI sẽ tự động ép kiểu 'product_id' sang dạng số nguyên (int).
    """
    for product in products:
        # Kiểm tra nếu id của sản phẩm trùng với product_id từ URL
        if product["id"] == product_id:
            return product
            
    # Nếu chạy hết vòng lặp mà không tìm thấy, trả về lỗi 404 chuẩn API
    raise HTTPException(status_code=404, detail="Không tìm thấy sản phẩm")

"""
=============================================================================
PHẦN 3: KẾT QUẢ ĐẦU RA KHI KIỂM TRA (TEST CASES)
1. GET /products/1   -> Trả về: {"id": 1, "name": "Laptop Dell", "price": 15000000}
2. GET /products/2   -> Trả về: {"id": 2, "name": "Chuột Logitech", "price": 350000}
3. GET /products/10  -> Trả về lỗi 404: {"detail": "Không tìm thấy sản phẩm"}
4. GET /products/abc -> Trả về lỗi 422: FastAPI tự động báo lỗi định dạng vì 'abc' không phải int
=============================================================================
"""
