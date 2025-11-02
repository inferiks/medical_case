import json
from pathlib import Path
from django.utils import timezone
import logging

logger = logging.getLogger(__name__)

ORDERS_FILE = Path(__file__).resolve().parents[1] / 'orders.json'

def _write_json(path: Path, data):
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open('w', encoding='utf-8') as f:
        json.dump(data, f, ensure_ascii=False, indent=2)
    logger.info(f"JSON записан в {path}")

def append_order_to_json(order):
    try:
        data = []
        if ORDERS_FILE.exists():
            text = ORDERS_FILE.read_text(encoding='utf-8').strip()
            if text:
                data = json.loads(text)
        
        snapshot = {
            "order_id": order.id,
            "name": order.name,
            "phone": order.phone,
            "email": order.email,
            "address": order.address,
            "created_at": order.created_at.isoformat(),
            "items": [
                {
                    "product_id": it.product_id,
                    "product_title": it.product.title if hasattr(it, 'product') else None,
                    "quantity": it.quantity,
                    "price": str(it.price)
                } for it in order.items.all()
            ]
        }

        data.append(snapshot)
        _write_json(ORDERS_FILE, data)
        logger.info(f"Order {order.id} appended to {ORDERS_FILE}")
    except Exception as e:
        logger.exception(f"Failed to append order {order.id} to {ORDERS_FILE}: {e}")

def notify_supplier(order):
    """Уведомление поставщика + запись в JSON"""
    logger.info(f"[MOCK] Supplier notified for order {order.id} (customer: {order.name})")
    
    resp = {"status": "success", "message": "Supplier notified"}
    
    order.status = 'notified'
    order.supplier_notified_at = timezone.now()
    order.supplier_response = {"mock": True, "note": "supplier was notified via mock"}
    order.save(update_fields=['status', 'supplier_notified_at', 'supplier_response'])
    
    append_order_to_json(order)
    
    return resp
