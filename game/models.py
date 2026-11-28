from django.db import models
from django.contrib.auth.models import User
class GameLevel(models.Model):
 level_number=models.PositiveIntegerField(unique=True);level_name=models.CharField(max_length=80);difficulty=models.CharField(max_length=30);initial_state=models.CharField(max_length=9);goal_state=models.CharField(max_length=9,default='123456780');time_limit=models.PositiveIntegerField(default=120);hint_text=models.CharField(max_length=255);is_active=models.BooleanField(default=True)
class GameResult(models.Model):
 player=models.ForeignKey(User,on_delete=models.CASCADE);level=models.ForeignKey(GameLevel,on_delete=models.CASCADE);moves=models.PositiveIntegerField();time_taken=models.PositiveIntegerField();score=models.PositiveIntegerField();completed=models.BooleanField(default=True);played_at=models.DateTimeField(auto_now_add=True)
