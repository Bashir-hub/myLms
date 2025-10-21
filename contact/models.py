from django.db import models

# Create your models here.

class ContactMessage(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField()
    subject = models.CharField(max_length=255)
    message = models.TextField()
    sent_at = models.DateTimeField(auto_now_add=True)

     
    # New field to track reply status
    is_replied = models.BooleanField(default=False)

    def __str__(self):
        return f"Message from {self.name} - {self.subject}"

