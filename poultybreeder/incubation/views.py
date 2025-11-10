from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login

def user_login(request):
    if request.method == 'POST':
        username = request.POST.get('login')
        password = request.POST.get('password')

        user = authenticate(request, username=username, password=password)

        if user is not None:
            login(request, user)
            return redirect('/')  # куда отправить после входа
        else:
            return render(request, 'incubation/login.html', {'error': 'Неверный логин или пароль'})

    return render(request, 'incubation/login.html')

from django.shortcuts import render
from django.utils import timezone
from .models import IncubationBatch, IncubationDayProfile

def dashboard(request):
    """Главная страница: список активных партий с параметрами текущего дня инкубации."""
    # Получаем активные партии пользователя
    active_batches = IncubationBatch.objects.filter(
        owner=request.user,
        is_active=True
    ).select_related('species')

    batches_data = []
    for batch in active_batches:
        # Текущий день инкубации (на сегодня)
        current_day = batch.incubation_day()

        # Получаем профиль дня для вида птицы и текущего дня
        try:
            day_profile = IncubationDayProfile.objects.get(
                species=batch.species,
                day_number=current_day
            )
        except IncubationDayProfile.DoesNotExist:
            day_profile = None

        # Формируем данные для шаблона
        batch_info = {
            'id': batch.id,
            'title': batch.title,
            'species_name': batch.species.name,
            'start_date': batch.start_date.strftime('%d.%m.%Y'),
            'current_day': current_day,
            'egg_count': batch.egg_count,
            'day_profile': day_profile,
        }
        batches_data.append(batch_info)

    context = {
        'batches': batches_data,
    }
    return render(request, 'incubation/dashboards.html', context)
