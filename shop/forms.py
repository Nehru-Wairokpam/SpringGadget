from django import forms

class WarrantyClaimForm(forms.Form):

    order_id = forms.CharField(label="Order ID", max_length=20)
    customer_name = forms.CharField(label="Customer Name", max_length=100)
    phone_number = forms.CharField(label="Phone Number", max_length=20)
    email = forms.EmailField(label="Email", required=False)
    issue_description = forms.CharField(label="Issue Description", widget=forms.Textarea)
    purchase_date = forms.DateField(label="Purchase Date", widget=forms.DateInput(attrs={'type': 'date'}))

    def clean_phone_number(self):
        phone = self.cleaned_data['phone_number']
        import re
        if not re.fullmatch(r'[6-9][0-9]{9}', phone):
            raise forms.ValidationError('Enter a valid 10-digit phone number ')
        return phone
