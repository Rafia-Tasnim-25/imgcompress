from django import forms


class ImageCompressForm(forms.Form):
    title = forms.CharField(max_length=120, required=False)
    image = forms.ImageField()