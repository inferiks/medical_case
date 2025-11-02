from django.core.management.base import BaseCommand
from django.db import connection
from orders.models import Order, OrderItem

class Command(BaseCommand):
    def handle(self, *args, **options):
        # Проверка подключения
        print("=== DATABASE CONNECTION ===")
        print(f"Database: {connection.settings_dict['NAME']}")
        print(f"User: {connection.settings_dict['USER']}")
        print(f"Host: {connection.settings_dict['HOST']}")
        
        # Проверка таблиц
        print("\n=== TABLES ===")
        with connection.cursor() as cursor:
            cursor.execute("""
                SELECT table_name FROM information_schema.tables 
                WHERE table_schema = 'public'
            """)
            for row in cursor.fetchall():
                print(f"  - {row[0]}")
        
        # Проверка данных
        print(f"\n=== DATA ===")
        print(f"Orders count: {Order.objects.count()}")
        print(f"OrderItems count: {OrderItem.objects.count()}")
        
        if Order.objects.exists():
            print("\nПоследний заказ:")
            last = Order.objects.last()
            print(f"  ID: {last.id}")
            print(f"  Name: {last.name}")
            print(f"  Items: {last.items.count()}")