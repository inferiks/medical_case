from rest_framework import generics, status
from rest_framework.response import Response
from .serializers import OrderCreateSerializer
from .utils import notify_supplier
import logging

logger = logging.getLogger(__name__)

class OrderCreateAPIView(generics.CreateAPIView):
    serializer_class = OrderCreateSerializer

    def perform_create(self, serializer):
        order = serializer.save()
        notify_supplier(order)
        return order

    def create(self, request, *args, **kwargs):
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        self.perform_create(serializer)
        order = serializer.instance
        resp = {
            "status": "success",
            "message": "Supplier notified",
            "order_id": order.id
        }
        logger.info(f"Order {order.id} created and supplier notified")
        return Response(resp, status=status.HTTP_201_CREATED)
