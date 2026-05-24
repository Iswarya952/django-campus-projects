import os
from reportlab.pdfgen import canvas
from django.conf import settings

def generate_certificate_pdf(student_name, event_title, cert_id):
    file_name = f"{cert_id}.pdf"
    file_path = os.path.join(settings.MEDIA_ROOT, "certificates", file_name)

    os.makedirs(os.path.dirname(file_path), exist_ok=True)

    c = canvas.Canvas(file_path)
    c.setFont("Helvetica-Bold", 18)
    c.drawString(200, 750, "Certificate of Participation")

    c.setFont("Helvetica", 14)
    c.drawString(100, 650, f"This is to certify that {student_name}")
    c.drawString(100, 620, f"has participated in the event: {event_title}")

    c.setFont("Helvetica", 12)
    c.drawString(100, 580, f"Certificate ID: {cert_id}")

    c.save()
    return f"certificates/{file_name}"