from typing import TypedDict

class Order(TypedDict):
    total_cents: int

def payable(order: Order) -> int:
    return order["total_cent"]

print(payable({"total_cents": 1299}))
