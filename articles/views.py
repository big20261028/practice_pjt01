from django.shortcuts import render, redirect
from django.contrib.auth import get_user_model

User = get_user_model()

# Create your views here.
def index(request):
    user_infos = User.objects.all()
    context = {
        'user_infos' : user_infos
    }
    return render(request, 'accounts/index.html', context)