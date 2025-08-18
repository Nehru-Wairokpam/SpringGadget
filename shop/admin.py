from django.contrib import admin
from .models import Item, Order

admin.site.register(Item)

@admin.register(Order)
class OrderAdmin(admin.ModelAdmin):
	list_display = ("order_id", "phone_number", "customer_name", "address")
