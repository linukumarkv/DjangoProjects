from django.db import models

# Create your models here.
class taskModelClass(models.Model):
    title=models.CharField(max_length=60)
    description =models.TextField(blank =True,null=True)
    is_completed=models.BooleanField(default=False)      
    created_at =models.DateTimeField(auto_now_add=True)

