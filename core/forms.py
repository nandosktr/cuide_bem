from django import forms
from .models import Anotacao, Idoso

class AnotacaoForm(forms.ModelForm):
    class Meta:
        model = Anotacao
        fields = ['tipo', 'observacoes']
        widgets = {
            'tipo': forms.TextInput(attrs={
                'class': 'w-full p-2 border border-gray-300 rounded',
                'placeholder': 'Ex: Remédio, Pressão, Banho...'
            }),
            'observacoes': forms.Textarea(attrs={
                'class': 'w-full p-2 border border-gray-300 rounded',
                'rows': 3,
                'placeholder': 'Observações adicionais...'
            }),
        }


class IdosoForm(forms.ModelForm):
    class Meta:
        model = Idoso
        fields = ['nome', 'idade', 'condicoes_medicas', 'responsavel']
        widgets = {
            'nome': forms.TextInput(attrs={'class': 'w-full p-2 border border-gray-300 rounded mb-2'}),
            'idade': forms.NumberInput(attrs={'class': 'w-full p-2 border border-gray-300 rounded mb-2'}),
            'condicoes_medicas': forms.Textarea(attrs={'class': 'w-full p-2 border border-gray-300 rounded mb-2', 'rows': 3}),
            'responsavel': forms.TextInput(attrs={'class': 'w-full p-2 border border-gray-300 rounded mb-2'}),
        }