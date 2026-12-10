user_id: int = 101
discount: float | None = None  # อาจจะเป็น float หรือ None ก็ได้

def greet(name: str, retry: int = 3) -> str:
    return f"Hello, {name} (retry={retry})"


print(f"{greet('suang')}")

from decimal import Decimal

# 1. ทดสอบ Immutable (int)
a: int = 10
b: int = a
print(f"Before: id(a)={id(a)}, id(b)={id(b)}, same_obj={a is b}")
a = 20
print(f"After : a={a}, b={b}, same_obj={a is b}")

# 2. ทดสอบ Mutable (list) - กับดักยอดฮิต!
x: list[int] = [1, 2]
y: list[int] = x
x.append(3)
print(f"Mutable Trap -> x={x}, y={y}, same_obj={x is y}")

# 3. ทดสอบการเงิน: float vs Decimal
print("Float bug  :", 0.1 + 0.2)
print("Decimal fix:", Decimal("0.1") + Decimal("0.2"))

# 4. เช็ก None อย่างถูกวิธี
token: str | None = None
if token is None:
    print("Token is missing (checked safely with 'is None')")