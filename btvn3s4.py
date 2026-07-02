from fastapi import FastAPI, Query, HTTPException

app = FastAPI()

products = [
    {"id": 1, "name": "Laptop", "price": 15000000},
    {"id": 2, "name": "Mouse", "price": 200000},
    {"id": 3, "name": "Keyboard", "price": 500000},
    {"id": 4, "name": "Monitor", "price": 3000000}
]

@app.get("/products")

def get_products(
    keyword: str | None = Query(default=None),
    max_price: float | None = Query(default=None)
):
    if max_price is not None and max_price < 0:
        raise HTTPException(status_code=400, detail="max_price không được âm")
        
    filtered_products = products
    
    if keyword:
        filtered_products = [p for p in filtered_products if keyword.lower() in p["name"].lower()]
        
    if max_price is not None:
        filtered_products = [p for p in filtered_products if p["price"] <= max_price]
        
    return filtered_products  
# input : keyword là từ khóa để tìm kiếm sản phẩm theo tên 
#         max_price mức giá tối thiểu để lọc sản phẩm 
# output : nếu hợp lệ (status 200 ) trả về 1 danh sách chứa các sản phẩm thỏa mãn điều kiện lọc 
# nếu lỗi thì api sẽ dừng và trả về lỗi 400 
