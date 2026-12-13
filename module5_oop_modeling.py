from typing import Protocol
from pydantic import BaseModel, Field, ValidationError


# 1. Data Model (ด่านหน้าตรวจสอบ Input)
class OrderRequest(BaseModel):
    order_id: str
    amount: float = Field(gt=0, description="Amount must be positive")


# 2. Interface / Contract (SOLID: Dependency Inversion)
class PaymentGateway(Protocol):
    def charge(self, order_id: str, amount: float) -> bool: ...


# 3. Implementation จริง vs ตัวจำลองสำหรับ Test
class PromptPayGateway:
    def charge(self, order_id: str, amount: float) -> bool:
        print(f"[PromptPay] Paid {amount:.2f} THB for {order_id}")
        return True


class MockGateway:
    def charge(self, order_id: str, amount: float) -> bool:
        print(f"[MOCK] Simulated payment {amount:.2f} for {order_id}")
        return True


# 4. Service Layer (Composition: รับ Gateway จากข้างนอก)
class CheckoutService:
    def __init__(self, gateway: PaymentGateway) -> None:
        self._gateway = gateway  # _ ข้างหน้าเป็นธรรมเนียมว่า "Private ใช้ภายใน Class นี้"

    def process(self, raw_data: dict[str, object]) -> bool:
        order = OrderRequest(**raw_data)  # แกะ dict แล้ว Validate ด้วย Pydantic
        return self._gateway.charge(order.order_id, order.amount)


if __name__ == "__main__":
    # ลองสลับระหว่าง PromptPayGateway() กับ MockGateway() ได้โดยไม่ต้องแก้ CheckoutService!
    service = CheckoutService(gateway=PromptPayGateway())

    print("--- Case 1: Valid Order ---")
    service.process({"order_id": "ORD-101", "amount": "250.50"})  # Pydantic แปลง str -> float ให้!

    print("\n--- Case 2: Invalid Order ---")
    try:
        service.process({"order_id": "ORD-102", "amount": -50})
    except ValidationError as e:
        print("Blocked bad input:", e.error_count(), "error(s) found")