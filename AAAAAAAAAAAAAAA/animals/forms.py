from django import forms
from .models import Animal

class AnimalForm(forms.ModelForm):
    class Meta:
        model = Animal
        fields = ['name', 'description', 'image', 'category', 'status']
        widgets = {
            'description': forms.Textarea(attrs={'rows': 3, 'placeholder': 'Описание животного...'}),
            'name': forms.TextInput(attrs={'placeholder': 'Имя животного'}),
        }
        labels = {
            'name': 'Кличка',
            'description': 'Описание',
            'image': 'Фотография',
            'category': 'Вид животного',
            'status': 'Статус',
        }