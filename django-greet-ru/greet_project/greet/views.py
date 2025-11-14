from django.shortcuts import render
from .models import UserName

# Главная страница: форма ввода имени и приветствие
def index(request):
    if request.method == 'POST':
        name = request.POST.get('name')  # Получаем имя из формы
        if name and name.strip():  # Проверяем, что поле не пустое
            UserName.objects.create(name=name.strip())
            return render(request, 'greet/index.html', {'name': name})
        else:
            error = 'Пожалуйста, введите имя!'
    else:
        error = None

    return render(request, 'greet/index.html', {'error': error})
