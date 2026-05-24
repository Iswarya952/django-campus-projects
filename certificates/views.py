from django.shortcuts import render
from django.contrib.auth.decorators import login_required
from .models import Certificate

@login_required
def my_certificates(request):
    certs = Certificate.objects.filter(student=request.user)
    return render(request, "certificates/my_certificates.html", {"certs": certs})