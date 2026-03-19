from django import forms
from habits.models import Habit

class HabitForm(forms.ModelForm):
    class Meta:
        model = Habit
        # Usamos los nombres exactos de tu imagen
        fields = ['nombre', 'descripcion', ]
        
        widgets = {
            'nombre': forms.TextInput(attrs={'class': 'w-full p-3 border rounded-lg focus:ring-2 focus:ring-green-500', 'placeholder': 'Ej: Leer 20 min'}),
            'descripcion': forms.Textarea(attrs={'class': 'w-full p-3 border rounded-lg', 'rows': 3}),
        }