from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.contrib.auth.models import User
from .forms import StudentRegisterForm

def login_view(request):
    if request.method == "POST":
        username = request.POST.get("username")
        password = request.POST.get("password")

        user = authenticate(request, username=username, password=password)
        if user:
            login(request, user)
            return redirect("dashboard")
        else:
            messages.error(request, "Invalid username or password")

    return render(request, "accounts/login.html")


def register_student(request):
    form = StudentRegisterForm()
    if request.method == "POST":
        form = StudentRegisterForm(request.POST)
        if form.is_valid():
            user = form.save(commit=False)
            user.set_password(form.cleaned_data['password'])
            user.save()

            # default role is STUDENT via signal
            messages.success(request, "Student registered successfully!")
            return redirect("login")

    return render(request, "accounts/register.html", {"form": form})


@login_required
def dashboard(request):
    role = request.user.profile.role

    if role == "ADMIN":
        return render(request, "accounts/admin_dashboard.html")
    elif role == "COORDINATOR":
        return render(request, "accounts/coordinator_dashboard.html")
    else:
        return render(request, "accounts/student_dashboard.html")


def logout_view(request):
    logout(request)
    return redirect("login")