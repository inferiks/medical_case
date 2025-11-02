from django.contrib import admin
from .models import Order, OrderItem

class OrderItemInline(admin.TabularInline):
    model = OrderItem
    extra = 0
    readonly_fields = ('product', 'quantity', 'price')

@admin.register(Order)
class OrderAdmin(admin.ModelAdmin):
    list_display = ('id','name','phone','status','created_at','supplier_notified_at')
    inlines = [OrderItemInline]
    readonly_fields = ('supplier_notified_at','supplier_response')
