from django.contrib import admin
from django.http import HttpResponse
from django.template.loader import render_to_string
from .models import Item, Order, WarrantyClaim



admin.site.register(Item)
admin.site.register(WarrantyClaim)


@admin.register(Order)
class OrderAdmin(admin.ModelAdmin):
	list_display = ("order_id", "phone_number", "customer_name", "address")

	actions = ["download_invoice"]

	def download_invoice(self, request, queryset):
		if queryset.count() == 1:
			order = queryset.first()
			html = render_to_string("shop/invoice.html", {"order": order})
			return HttpResponse(html, content_type="text/html")
		else:
			self.message_user(request, "Please select only one order to view the invoice.")
	download_invoice.short_description = "Download Invoice for selected order"
