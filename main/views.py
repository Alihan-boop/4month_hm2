from django.shortcuts import render
from datetime import datetime

# Create your views here.

def index(request):
    context = {
        "username": "Иван",
        "numbers": [1, 2, 3, 4, 5],
        "info": {"title": "Django урок", "author": "Петя"},
        "date": datetime.now(),
        "posts": [
            {"title": "Первая запись", "text": "Учусь Django"},
            {"title": "Вторая запись", "text": "Контекст работает!"}
        ],
        "age": 20,
        "name": "Иван",
        "city": "Москва"
    }
    return render(request, "index.html", context)