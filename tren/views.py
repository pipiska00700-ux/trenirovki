from django.http import Http404, HttpResponse
from django.shortcuts import render, get_object_or_404, redirect
from .models import Tren, Feedbacks, Types
from tren.forms import TrenForm, KaloriiForm


# Create your views here.


def home(request):
    return render(request, 'tren/home.html')


def types(request):
    tren_types = Types.objects.all()
    context = {
        'info': tren_types,
    }
    return render(request, 'tren/types.html', context)


def o_type(request, slug2):
    type = Types.objects.get(slug2=slug2)
    Tren_list = type.tren_set.all()
    context = {
        'type': type,
        'tren_list': Tren_list,
    }
    return render(request, 'tren/o_type.html', context)


def about(request, slug):
    info = get_object_or_404(Tren, slug=slug)
    context = {
        'info': info
    }
    return render(request, 'tren/about.html', context)


def feedback(request):
    if request.method == 'POST':
        form = TrenForm(request.POST)
        if form.is_valid():
            print(form.cleaned_data)
            name = form.cleaned_data['name']
            surname = form.cleaned_data['surname']
            date_of_birth = form.cleaned_data['date_of_birth']
            feedback = form.cleaned_data['feedback']
            Feedbacks.objects.create(
                name=name,
                surname=surname,
                date_of_birth=date_of_birth,
                feedback=feedback)
            context = {
                'name': name,
                'surname': surname,
                'date_of_birth': date_of_birth,
                'feedback': feedback,
            }
            return render(request, 'tren/done.html', context)
        context = {
            'form': form,
        }
        return render(request, 'tren/feedback.html', context)
    form = TrenForm()
    context = {
        'form': form,
    }
    return render(request, 'tren/feedback.html', context)


def done(request):
    return render(request, 'tren/done.html')


def kalorii(request):
    context = {}

    if request.method == 'POST':
        try:

            gender = request.POST.get('gender', 'male')

            weight_raw = request.POST.get('weight') or '0'
            height_raw = request.POST.get('height') or '0'
            age_raw = request.POST.get('age') or '0'
            activity_raw = request.POST.get('activity') or '1.2'

            weight = float(weight_raw)
            height = float(height_raw)
            age = float(age_raw)
            activity = float(activity_raw)

            # Защита от деления на ноль или пустых расчетов
            if weight > 0 and height > 0 and age > 0:
                # Формула Миффлина-Сан Жеора
                if gender == 'male':
                    bmr = (10 * weight) + (6.25 * height) - (5 * age) + 5
                else:
                    bmr = (10 * weight) + (6.25 * height) - (5 * age) - 161

                total_calories = round(bmr * activity)

                # Передаем результаты в шаблон
                context['total_calories'] = total_calories
                context['loss_calories'] = round(total_calories * 0.85)
                context['gain_calories'] = round(total_calories * 1.15)

        except (ValueError, TypeError):
            # Если переданы совсем некорректные данные, просто не считаем
            context['error'] = "Пожалуйста, введите корректные числовые значения."

    return render(request, 'tren/kalorii.html', context)  # Укажите здесь ваше имя HTML-файла

def kalori(request):
    if request.method == 'POST':
        form = KaloriiForm(request.POST)
        if form.is_valid():
            context = {}
            print(form.cleaned_data)
            gender = form.cleaned_data['gender']
            weight_raw = form.cleaned_data['weight']
            height_raw = form.cleaned_data['height']
            age_raw = form.cleaned_data['age']
            activity_raw = form.cleaned_data['activity']

            weight = float(weight_raw)
            height = float(height_raw)
            age = float(age_raw)
            activity = float(activity_raw)

            if weight > 0 and height > 0 and age > 0:
                if gender == 'male':
                    bmr = (10 * weight) + (6.25 * height) - (5 * age) + 5
                else:
                    bmr = (10 * weight) + (6.25 * height) - (5 * age) - 161

                total_calories = round(bmr * activity)

                context['total_calories'] = total_calories
                context['loss_calories'] = round(total_calories * 0.85)
                context['gain_calories'] = round(total_calories * 1.15)
                context['form'] = KaloriiForm(request.POST)
            return render(request, 'tren/kalori.html', context)

        context = {
            'form': form,
        }
        return render(request, 'tren/kalori.html', context)
    form = KaloriiForm()
    context = {
        'form': form,
    }
    return render(request, 'tren/kalori.html', context)