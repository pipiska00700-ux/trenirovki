from django import forms


class TrenForm(forms.Form):
    name = forms.CharField(
        max_length=55,
        min_length=2,
        label='имя',
        widget=forms.TextInput(
            attrs={
                'type': 'text',
                'class': 'form-control'
            }),
        error_messages={
            'max_length': 'слишком много символов',
            'min_length': 'недостаточно символов',
            'required': 'пустое поле',
        })
    surname = forms.CharField(
        max_length=55,
        min_length=2,
        label='фамилия',
        widget=forms.TextInput(
            attrs={
                'type': 'text',
                'class': 'form-control',
            }),
        error_messages={
            'max_length': 'слишком много символов',
            'min_length': 'недостаточно символов',
            'required': 'пустое поле',
        }
    )
    date_of_birth = forms.DateField(
        label='дата рождения',
        widget=forms.DateInput(
            format='%d-%m-%Y',
            attrs={
                'type': 'date',
                'class': 'form-control',
            }),
        error_messages={
            'required': 'пустое поле',
        }
    )
    feedback = forms.CharField(
        max_length=555,
        min_length=8,
        label='отзыв',
        widget=forms.Textarea(
            attrs={
                'type': 'textarea',
                'class': 'form-control',
                'rows': '5',
            }),
        error_messages={
            'max_length': 'слишком много символов',
            'min_length': 'слишком короткий отзыв',
            'required': 'пустое поле',
        }
    )
