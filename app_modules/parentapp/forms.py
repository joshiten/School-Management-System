from django import forms
from app_modules.adminapp import models
from django.contrib.auth.forms import AuthenticationForm
from django.db.models import Q
from django.contrib.auth import get_user_model

class CustomAuthenticationForm(AuthenticationForm):
    def clean_username(self):
        username = self.cleaned_data.get('username')
        if username:
            user = get_user_model().objects.filter(Q(username=username) | Q(phone=username))
            if user:
                return username
            raise forms.ValidationError("User with this email or phone does not exist.")
        return username
                
class StudentLeaveRequestForm(forms.ModelForm):
    class Meta:
        model = models.StudentLeaveRequest
        fields = ['from_date','to_date','reason']
        
       
class NewsLetterForm(forms.ModelForm):
    class Meta:
        model = models.NewsLetter
        fields = ['email']
        
        
class StudentFeedbackForm(forms.ModelForm):
    class Meta:
        model = models.Feedback
        fields = "__all__"
        exclude = ('user',)
        
        