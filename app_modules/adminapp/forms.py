from django import forms 

from app_modules.adminapp import models

from django.contrib.auth.forms import AuthenticationForm

from django.db.models import Q

from django.contrib.auth import get_user_model





class UserForm(forms.ModelForm):

    password2 = forms.CharField(max_length=255)

    class Meta:

        model = models.User

        fields = ['first_name', 'last_name', 'email', 'phone', 'password']



    def clean_email(self):

        email = self.cleaned_data.get('email')

        if models.User.objects.filter(username=email).exists():

            raise forms.ValidationError("This email is already registered.")

        return email



    def clean_password2(self):

        password1 = self.cleaned_data.get('password')

        password2 = self.cleaned_data.get('password2')



        if password1 and password2 and password1 != password2:

            raise forms.ValidationError("Passwords do not match.")

        return password2

    

    def save(self, commit=True):

        user = super().save(commit=False)

        user.username = user.email

        if commit:

            user.set_password(self.cleaned_data['password'])

            user.save()



        return user



    

class CustomAuthenticationForm(AuthenticationForm):

    def clean_username(self):

        username = self.cleaned_data.get('username')

        if username:

            user = get_user_model().objects.filter(Q(username=username) | Q(phone=username))

            if user:

                return username

            raise forms.ValidationError("User with this email or phone does not exist.")

        return username

    

class ResetPasswordForm(forms.Form):

    email = forms.EmailField(required=True)

    password = forms.CharField(widget=forms.PasswordInput, required=True)

    confirm_password = forms.CharField(widget=forms.PasswordInput, required=True)




class MealForm(forms.ModelForm):

    class Meta:

        model = models.Meal

        fields = "__all__"
    

class BreakFastForm(forms.ModelForm):

    class Meta:

        model = models.BreakFast

        fields = "__all__"

        

class SnacksForm(forms.ModelForm):

    class Meta:

        model = models.Snacks

        fields = "__all__"

        

class LunchForm(forms.ModelForm):

    class Meta:

        model = models.Lunch

        fields = "__all__"

        



class HolidaysForm(forms.ModelForm):

    class Meta:

        model = models.Holidays

        fields = "__all__"

        

class EventsForm(forms.ModelForm):

    class Meta:

        model = models.Events

        fields = "__all__"

        

class CourseForm(forms.ModelForm):

    class Meta:

        model = models.Course

        fields = "__all__"

        

class StandardForm(forms.ModelForm):

    class Meta:

        model = models.Standard

        fields = "__all__"

    

class NationalityForm(forms.ModelForm):

    class Meta:

        model = models.Nationality

        fields = "__all__"

        

class CasteForm(forms.ModelForm):

    class Meta:

        model = models.Caste

        fields = "__all__"

        

class ReligionForm(forms.ModelForm):

    class Meta:

        model = models.Religion

        fields = "__all__"

            

class StudentHouseForm(forms.ModelForm):

    class Meta:

        model = models.StudentHouse

        fields = "__all__"

        

class BloodGroupForm(forms.ModelForm):

    class Meta:

        model = models.BloodGroup

        fields = "__all__"

        

class DesignationForm(forms.ModelForm):

    class Meta:

        model = models.Designation

        fields = "__all__"

        

class PositionForm(forms.ModelForm):

    class Meta:

        model = models.Position

        fields = "__all__"

        

class AssignmentForm(forms.ModelForm):

    class Meta:

        model = models.Assignment

        fields = "__all__"

        # exclude = ('user',)

        

        

class WorksheetForm(forms.ModelForm):

    class Meta:

        model = models.Worksheet

        fields = "__all__"

        # exclude = ('user',)

        

class FeedbackForm(forms.ModelForm):

    class Meta:

        model = models.Feedback

        fields = "__all__"

        

class MessagesForm(forms.ModelForm):

    class Meta:

        model = models.Messages

        fields = "__all__"

        

class StaffForm(forms.ModelForm):

    class Meta:

        model = models.Staff

        fields = "__all__"

        

class AdmissionEnquiryForm(forms.ModelForm):

    class Meta:

        model = models.AdmissionEnquiry

        fields = "__all__"

        

class FollowUpDetailsForm(forms.ModelForm):

    class Meta:

        model = models.FollowUpDetails

        fields = "__all__"

        

class DailyPhotosDetailsForm(forms.ModelForm):

    class Meta:

        model = models.DailyPhotosDetails

        fields = "__all__"

        

class TimeTableForm(forms.ModelForm):

    class Meta:

        model = models.TimeTable

        fields = "__all__"

class WeeklyTimeTableForm(forms.ModelForm):
    class Meta:
        model = models.WeeklyTimeTable
        fields = "__all__"        


class StudentForm(forms.ModelForm):

    class Meta:

        model = models.Student

        fields = "__all__"

        widgets = {

            'admission_id': forms.TextInput(attrs={'readonly': 'readonly'})

        }

    def clean(self):
        cleaned_data = super().clean()
        max_size_kb = 12 * 1024  # 12 KB

        for field in ['image', 'aadhar_image', 'birth_certificate']:
            file = cleaned_data.get(field)
            if file and file.size > max_size_kb:
                self.add_error(field, f"{field.replace('_', ' ').title()} must be less than 12KB.")


class AdmissionStudentForm(forms.ModelForm):

    class Meta:

        model = models.Student

        fields = "__all__"

        # fields = ['register_date','firstparent_name','secondparent_name','firstparent_relation',

        #           'secondparent_relation','firstparent_email','firstparent_phone','remarks']

        

class StudentLeaveRequestForm(forms.ModelForm):

    class Meta:

        model = models.StudentLeaveRequest

        fields = "__all__"

        exclude = ('user',)

        

class SyllabusForm(forms.ModelForm):

    class Meta:

        model = models.Syllabus

        fields = "__all__"

        

class BasicFeeForm(forms.ModelForm):

    class Meta:

        model = models.BasicFee

        fields = "__all__"

        

class StudentFeeDetailForm(forms.ModelForm):

    class Meta:

        model = models.StudentFeeDetail

        fields = "__all__"

        

class IDCardTemplateForm(forms.ModelForm):

    class Meta:

        model = models.IDCardTemplate

        fields = "__all__"

        

class BlogForm(forms.ModelForm):

    class Meta:

        model = models.Blog

        fields = "__all__"

        

class TestimonialForm(forms.ModelForm):

    class Meta:

        model = models.Testimonial

        fields = "__all__"

        

class TestimonialVideoForm(forms.ModelForm):

    class Meta:

        model = models.TestimonialVideo

        fields = "__all__"

        

        

class BasicDetailsForm(forms.ModelForm):

    class Meta:

        model = models.BasicDetails

        fields = "__all__"

        

class BasicImagesForm(forms.ModelForm):

    class Meta:

        model = models.BasicImages

        fields = "__all__"

        