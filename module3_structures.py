import time

# 1. ทดสอบประสิทธิภาพ Lookup: list (O(n)) vs set (O(1)) กับข้อมูล 1,000,000 ตัว
size = 1_000_000
data_list = list(range(size))
data_set = set(range(size))
target = 999_999  # ตัวสุดท้าย

start = time.perf_counter()
_ = target in data_list
list_time = (time.perf_counter() - start) * 1000

start = time.perf_counter()
_ = target in data_set
set_time = (time.perf_counter() - start) * 1000

print(f"List lookup: {list_time:.4f} ms")
print(f"Set  lookup: {set_time:.4f} ms")

# 2. การใช้ dict.get() อย่างปลอดภัย + Comprehension
raw_orders = [
    {"id": "ORD-1", "status": "PAID", "amount": 500},
    {"id": "ORD-2", "status": "CANCELLED", "amount": 200},
    {"id": "ORD-3", "status": "PAID", "amount": 1200},
]

# สร้าง Dict เก็บเฉพาะออเดอร์ที่ PAID
paid_amounts = {
    o["id"]: o["amount"]
    for o in raw_orders
    if o.get("status") == "PAID"
}
print("Paid Orders:", paid_amounts)
print("Check ORD-99 safely:", paid_amounts.get("ORD-99", 0))