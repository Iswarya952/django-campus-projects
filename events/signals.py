import uuid
from django.db.models.signals import post_save
from django.dispatch import receiver
from .models import Attendance
from certificates.models import Certificate
from certificates.utils import generate_certificate_pdf

@receiver(post_save, sender=Attendance)
def create_certificate(sender, instance, created, **kwargs):
    if instance.is_present:
        reg = instance.registration
        student = reg.student
        event = reg.event

        cert_exists = Certificate.objects.filter(student=student, event=event).exists()
        if not cert_exists:
            cert_id = str(uuid.uuid4())[:8]
            pdf_path = generate_certificate_pdf(student.username, event.title, cert_id)

            Certificate.objects.create(
                student=student,
                event=event,
                certificate_id=cert_id,
                pdf_file=pdf_path
            )