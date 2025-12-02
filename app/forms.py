from django import forms
from django.core.validators import ValidationError 


class CommentsForm(forms.Form):
    name = forms.CharField(label='Ваше имя')
    comment = forms.CharField(label='Ваш комментарий')

    def clean_name(self):
        data = self.cleaned_data['name']

        for alpha in data:
            if alpha.isdigit():
              raise ValidationError('Нельзя вводить числа!') 
        print(data.isdigit())
        
        return data 
        
    