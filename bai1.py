from fastapi import FastAPI, HTTPException, status
from pydantic import BaseModel

app = FastAPI()

orders_db = [
    {
        "id": 1,
        "customer_name": "Nguyen Van A",
        "total_amount": 1500000.0,
        "status": "PENDING",
        "profit_margin": 0.25,
        "supplier_id": "SUP_DELL_01"
    },
    {
        "id": 2,
        "customer_name": "Tran Thi B",
        "total_amount": 350000.0,
        "status": "DELIVERING",
        "profit_margin": 0.30,
        "supplier_id": "SUP_LOGI_02"
    }
]

class StatusUpdate(BaseModel):
    status: str

class OrderStatusResponse(BaseModel):
    id: int
    customer_name: str
    total_amount: float
    status: str

@app.patch("/orders/{order_id}/status", response_model=OrderStatusResponse)
def update_order_status(order_id: int, status_data: StatusUpdate):
    valid_statuses = ["PENDING", "DELIVERING", "DELIVERED", "CANCELLED"]
    new_status = status_data.status.upper()
    
    if new_status not in valid_statuses:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=f"Trạng thái không hợp lệ. Chỉ chấp nhận: {valid_statuses}"
        )
        
    for order in orders_db:
        if order["id"] == order_id:
            order["status"] = new_status
            return order
            
    raise HTTPException(
        status_code=status.HTTP_404_NOT_FOUND,
        detail="Order not found"
    )