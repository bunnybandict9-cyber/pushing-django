from django.db import models

# Create your models here.
class Contact(models.Model):
    Full_Name=models.CharField(max_length=50)
    email=models.EmailField()
    message=models.TextField()
    Created_at=models.DateTimeField(null=True,blank=True)

    def __str__(self):
        return self.Full_Name






















