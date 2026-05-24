from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from .models import Event, EventRegistration, Attendance
from django.contrib import messages

@login_required
def event_list(request):
    events = Event.objects.all()
    return render(request, "events/event_list.html", {"events": events})


@login_required
def register_event(request, event_id):
    event = get_object_or_404(Event, id=event_id)

    if request.user.profile.role != "STUDENT":
        messages.error(request, "Only students can register!")
        return redirect("event_list")

    EventRegistration.objects.get_or_create(event=event, student=request.user)
    messages.success(request, "Registered successfully!")
    return redirect("event_list")


@login_required
def registrations_for_event(request, event_id):
    event = get_object_or_404(Event, id=event_id)
    regs = EventRegistration.objects.filter(event=event)
    return render(request, "events/registrations.html", {"event": event, "regs": regs})


@login_required
def mark_attendance(request, reg_id):
    reg = get_object_or_404(EventRegistration, id=reg_id)
    attendance, created = Attendance.objects.get_or_create(registration=reg)
    attendance.is_present = True
    attendance.save()

    messages.success(request, "Attendance marked present!")
    return redirect("registrations_for_event", event_id=reg.event.id)