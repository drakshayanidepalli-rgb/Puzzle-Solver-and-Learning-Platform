from django.db import models
from django.contrib.auth.models import User
class PlayerProfile(models.Model):
 user=models.OneToOneField(User,on_delete=models.CASCADE,related_name='player_profile');full_name=models.CharField(max_length=120);created_at=models.DateTimeField(auto_now_add=True)
 def __str__(self): return self.full_name
