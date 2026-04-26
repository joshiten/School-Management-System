from django import forms 

from app_modules.userapp import models

from app_modules.adminapp.models import AdmissionEnquiry,Staff



class ContactUsForm(forms.ModelForm):

    class Meta:

        model = models.ContactUs

        fields = "__all__"

        

class AdmissionForm(forms.ModelForm):

    class Meta:

        model = AdmissionEnquiry

        fields = "__all__"

        

class StaffForm(forms.ModelForm):

    class Meta:

        model = Staff

        fields = "__all__"

        

class UserAboutForm(forms.ModelForm):

    class Meta:

        model = models.UserAbout

        fields = "__all__"

        

class AboutParameterForm(forms.ModelForm):

    class Meta:

        model = models.AboutParameter

        fields = "__all__"

        

class UserWeDoForm(forms.ModelForm):

    class Meta:

        model = models.UserWeDo

        fields = "__all__"



class WhyChooseUsForm(forms.ModelForm):

    class Meta:

        model = models.WhyChooseUs

        fields = "__all__"



class FoundationalSkillsForm(forms.ModelForm):

    class Meta:

        model = models.FoundationalSkills

        fields = "__all__"



class ClassTimingForm(forms.ModelForm):

    class Meta:

        model = models.ClassTiming

        fields = "__all__"



class ServicesForm(forms.ModelForm):

    class Meta:

        model = models.Services

        fields = "__all__"

    

class FoundersForm(forms.ModelForm):

    class Meta:

        model = models.Founders

        fields = "__all__"

        
class ProgramsForm(forms.ModelForm):

    class Meta:

        model = models.Programs

        fields = "__all__"

        
class FranchiseEnquiryForm(forms.ModelForm):
    class Meta:
        model = models.FranchiseEnquiry
        fields = "__all__"
    
