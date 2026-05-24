from django.db import models
from django.contrib.auth.models import User
from events.models import Event

class Certificate(models.Model):
    student = models.ForeignKey(User, on_delete=models.CASCADE)
    event = models.ForeignKey(Event, on_delete=models.CASCADE)
    certificate_id = models.CharField(max_length=100, unique=True)
    pdf_file = models.FileField(upload_to="certificates/")
    generated_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.student.username} - {self.event.title}"