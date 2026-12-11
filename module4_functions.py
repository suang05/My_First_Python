import functools
import time
from collections.abc import Callable, Generator
from typing import Any


# 1. Production Decorator: วัดเวลาการทำงานของ Function
def measure_time(func: Callable[..., Any]) -> Callable[..., Any]:
    @functools.wraps(func)
    def wrapper(*args: Any, **kwargs: Any) -> Any:
        start = time.perf_counter()
        result = func(*args, **kwargs)
        elapsed_ms = (time.perf_counter() - start) * 1000
        print(f"[METRIC] {func.__name__} took {elapsed_ms:.2f} ms")
        return result
    return wrapper


# 2. Early Return (Guard Clause) + match/case
@measure_time
def process_payment(amount: float, method: str | None) -> str:
    if amount <= 0:
        return "ERROR: Amount must be positive"
    if method is None:
        return "ERROR: Payment method is required"

    match method.upper():
        case "CARD" | "PROMPTPAY":
            return f"PAID {amount:.2f} via {method.upper()}"
        case _:
            return f"UNSUPPORTED method: {method}"


# 3. Generator: ประหยัด RAM ด้วย yield (จำลองการอ่าน Log ทีละบรรทัด)
def stream_logs(total: int) -> Generator[str, None, None]:
    for i in range(1, total + 1):
        yield f"Log-entry-#{i}"


if __name__ == "__main__":
    print(process_payment(500, "promptpay"))
    print(process_payment(-10, "card"))

    # Generator จะยังไม่ทำงานจนกว่าจะโดนวน Loop ดึงค่าทีละตัว
    logs = stream_logs(3)
    for line in logs:
        print("Streaming:", line)