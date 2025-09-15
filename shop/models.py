# Model to store warranty claims


from django.db import models


class Item(models.Model):
	name = models.CharField(max_length=100)
	price = models.DecimalField(max_digits=10, decimal_places=2)
	description = models.TextField(blank=True)

	image1 = models.ImageField(upload_to='item_images/', blank=True, null=True)
	image2 = models.ImageField(upload_to='item_images/', blank=True, null=True)
	quantity = models.PositiveIntegerField(default=0)

	def __str__(self):
		return self.name

class Order(models.Model):
	total_amount = models.DecimalField(max_digits=12, decimal_places=2, default=0)
	item = models.ForeignKey(Item, on_delete=models.CASCADE)
	customer_name = models.CharField(max_length=100)
	phone_number = models.CharField(max_length=20, blank=True)
	address = models.TextField()
	quantity = models.PositiveIntegerField(default=1)
	created_at = models.DateTimeField(auto_now_add=True)
	is_cod = models.BooleanField(default=True)

	@property
	def total_price(self):
		delivery_charge = 50
		return float(self.item.price) * self.quantity + delivery_charge

	@property
	def order_id(self):
		return f"SGON{self.id:03d}"

	def __str__(self):
		return f"Order {self.order_id} - {self.item.name} (x{self.quantity})"
class WarrantyClaim(models.Model):
	order_id = models.CharField(max_length=20)
	customer_name = models.CharField(max_length=100)
	phone_number = models.CharField(max_length=20)
	email = models.EmailField(blank=True)
	issue_description = models.TextField()
	purchase_date = models.DateField()
	submitted_at = models.DateTimeField(auto_now_add=True)

	def __str__(self):
		return f"WarrantyClaim for {self.order_id} by {self.customer_name}"