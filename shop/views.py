# Simple order_success view
from django.shortcuts import render

def order_success(request):
	return render(request, 'shop/order_success.html')

from django.shortcuts import render, get_object_or_404, redirect
from .models import Item, Order
from .forms import WarrantyClaimForm
# Warranty claim view
def claim_warranty(request):
	from .models import WarrantyClaim
	if request.method == 'POST':
		form = WarrantyClaimForm(request.POST)
		if form.is_valid():
			WarrantyClaim.objects.create(
				order_id=form.cleaned_data['order_id'],
				customer_name=form.cleaned_data['customer_name'],
				phone_number=form.cleaned_data['phone_number'],
				email=form.cleaned_data['email'],
				issue_description=form.cleaned_data['issue_description'],
				purchase_date=form.cleaned_data['purchase_date']
			)
			return render(request, 'shop/claim_warranty_success.html', {'form': form})
	else:
		form = WarrantyClaimForm()
	return render(request, 'shop/claim_warranty_form.html', {'form': form})
from django.views.decorators.csrf import csrf_exempt

def item_list(request):
	items = Item.objects.all()
	return render(request, 'shop/item_list.html', {'items': items})

def item_detail(request, item_id):
	item = get_object_or_404(Item, id=item_id)
	return render(request, 'shop/item_detail.html', {'item': item})

@csrf_exempt
def buy_now(request, item_id):
	item = get_object_or_404(Item, id=item_id)
	if request.method == 'POST':
		name = request.POST.get('name')
		phone = request.POST.get('phone')
		address = request.POST.get('address')
		quantity = int(request.POST.get('quantity', 1))
		import re
		phone_valid = re.fullmatch(r'[6-9][0-9]{9}', phone or '')
		if not phone_valid:
			return render(request, 'shop/buy_now.html', {
				'item': item,
				'quantity': quantity,
				'error': 'Enter a valid 10-digit phone number starting with 9, 8, 7, or 6.',
				'name': name,
				'address': address,
				'phone': phone
			})
		delivery_charge = 50
		total_amount = float(item.price) * quantity + delivery_charge
		order = Order.objects.create(
			item=item,
			customer_name=name,
			phone_number=phone,
			address=address,
			quantity=quantity,
			is_cod=True,
			total_amount=total_amount
		)
		return render(request, 'shop/order_success.html', {'order': order})
	# Get quantity from GET params for prefill
	quantity = int(request.GET.get('quantity', 1))
	return render(request, 'shop/buy_now.html', {'item': item, 'quantity': quantity})
