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
            'required': 'пустое поле, укажите ваше имя',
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
            'required': 'пустое поле, укажите вашу фамилию',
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
            'required': 'пустое поле, укажите вашу дату рождения',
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
            'max_length': 'слишком длинный отзыв',
            'min_length': 'слишком короткий отзыв',
            'required': 'пустое поле, напишите отзыв',
        }
    )


class KaloriiForm(forms.Form):
    GENDER_CHOICES = (
        ('male', 'мужской'),
        ('female', 'женский'),
    )
    gender = forms.ChoiceField(
        choices=GENDER_CHOICES,
        widget=forms.RadioSelect(
            attrs={
                'class': "form-group",
            }),
        label='Пол',
        error_messages={
            'required': 'пустое поле, укажите ваш пол'
        }
    )

    weight = forms.IntegerField(
        label='Вес (кг)',
        widget=forms.NumberInput(
            attrs={
                'class': "form-control",
            }),
        max_value=350,
        min_value=20,
        error_messages={
            'required': 'пустое поле, укажите ваш вес',
            'max_value': 'слишком большой вес',
            'min_value': 'слишком маленький вес',
        }
    )

    height = forms.IntegerField(
        label='Рост (см) ',
        widget=forms.NumberInput(
            attrs={
                'class': "form-control",
            }),
        max_value=250,
        min_value=100,
        error_messages={
            'required': 'пустое поле, укажите ваш рост',
            'max_value': 'слишком высокий рост',
            'min_value': 'слишком низкий рост',
        }
    )

    age = forms.IntegerField(
        label='Возраст (лет)',
        widget=forms.NumberInput(
            attrs={
                'class': "form-control",
            }),
        max_value=120,
        min_value=12,
        error_messages={
            'required': 'пустое поле, укажите ваш возраст',
            'max_value': 'слишком большой возраст',
            'min_value': 'слишком маленький возраст',
        }
    )

    ACTIVITY_CHOICES = (
        ('', '------------------'),
        ('1.2', 'Минимальная активность (сидячая работа)'),
        ('1.375', 'Слабая активность (тренировки 1-3 раза в неделю)'),
        ('1.55', 'Средняя активность (тренировки 3-5 раз в неделю)'),
        ('1.725', 'Высокая активность (тяжелые нагрузки каждый день)'),
    )
    activity = forms.ChoiceField(
        choices=ACTIVITY_CHOICES,
        label='Уровень физической активности:',
        widget=forms.Select(
            attrs={
                'class': 'form-control'
            }),
        error_messages={
            'required': 'пустое поле, укажите ваш уровень физической активности'

        }
    )
