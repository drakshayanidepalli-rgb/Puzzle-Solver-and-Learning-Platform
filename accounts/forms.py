from django import forms
from django.contrib.auth.models import User
class RegisterForm(forms.Form):
 full_name=forms.CharField(max_length=120);username=forms.CharField(max_length=150);email=forms.EmailField();password=forms.CharField(widget=forms.PasswordInput);confirm_password=forms.CharField(widget=forms.PasswordInput)
 def clean_username(self):
  v=self.cleaned_data['username'].strip()
  if User.objects.filter(username__iexact=v).exists(): raise forms.ValidationError('Username already exists.')
  return v
 def clean_email(self):
  v=self.cleaned_data['email'].strip().lower()
  if User.objects.filter(email__iexact=v).exists(): raise forms.ValidationError('Email already exists.')
  return v
 def clean(self):
  d=super().clean()
  if d.get('password')!=d.get('confirm_password'): self.add_error('confirm_password','Passwords do not match.')
  if d.get('password') and len(d['password'])<8: self.add_error('password','Use at least 8 characters.')
  return d
