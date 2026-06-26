from django import forms
from .models import Categoria

 
class ProductoForm(forms.Form):
	nombre = forms.CharField(
    	max_length=40,
        label="Nombre del producto",
        widget=forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Ej. Televisor 4K'})
	)
	precio = forms.IntegerField(
    	min_value=0,
        label="Precio (€)",
        widget=forms.NumberInput(attrs={'class': 'form-control', 'placeholder': '0'})
	)
	stock = forms.IntegerField(
    	min_value=0,
    	initial=0,
        label="Stock",
        widget=forms.NumberInput(attrs={'class': 'form-control', 'placeholder': '0'})
	)
	categoria = forms.ModelChoiceField(
        queryset=Categoria.objects.all(),
        label="Categoría",
        widget=forms.Select(attrs={'class': 'form-select'})
	)
	imagen = forms.ImageField(
        required=False,
        label="Imagen (opcional)",
        widget=forms.FileInput(attrs={'class': 'form-control'})
	)
 
