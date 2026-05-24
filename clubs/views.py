from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from .models import Club
from django.contrib.auth.models import User

@login_required
def club_list(request):
    clubs = Club.objects.all()
    return render(request, "clubs/club_list.html", {"clubs": clubs})