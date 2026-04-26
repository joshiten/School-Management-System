from django.db import models

from app_modules.base.models import BaseModel

from django.urls import reverse

# Create your models here.





class ContactUs(BaseModel):

    name = models.CharField(max_length=255,null=True,blank=True)

    email = models.EmailField(null=True,blank=True)

    message = models.TextField(null=True,blank=True)

    

    

class UserAbout(BaseModel):

    title = models.TextField(null=True,blank=True)
    video_image = models.ImageField(upload_to='about_video-image',null=True,blank=True)
    wedo_image = models.ImageField(upload_to='wedo_image',null=True,blank=True)
    
    video_url = models.TextField(null=True,blank=True)

    text = models.TextField(null=True,blank=True)

    mission_title = models.TextField(null=True,blank=True)

    mission = models.TextField(null=True,blank=True)

    mission_image = models.ImageField(upload_to='mission_image',null=True,blank=True)

    vision_image = models.ImageField(upload_to='vision_image',null=True,blank=True)

    vision_title = models.TextField(null=True,blank=True)

    vision = models.TextField(null=True,blank=True)

    

    def get_update_url(self):

        return reverse('adminapp:userabout_update', kwargs={'pk': self.pk})

    

    def get_delete_url(self):

        return reverse('adminapp:userabout_delete', kwargs={'pk': self.pk})

    

class AboutParameter(BaseModel):

    name = models.TextField(null=True,blank=True)

    

    def get_update_url(self):

        return reverse('adminapp:aboutparameter_update', kwargs={'pk': self.pk})

    

    def get_delete_url(self):

        return reverse('adminapp:aboutparameter_delete', kwargs={'pk': self.pk})

    

class UserWeDo(BaseModel):

    name = models.TextField(null=True,blank=True)

    

    def get_update_url(self):

        return reverse('adminapp:userwedo_update', kwargs={'pk': self.pk})

    

    def get_delete_url(self):

        return reverse('adminapp:userwedo_delete', kwargs={'pk': self.pk})

    

class WhyChooseUs(BaseModel):

    title = models.CharField(max_length=255,null=True,blank=True)

    description = models.TextField(null=True,blank=True)

    

    def get_update_url(self):

        return reverse('adminapp:whychooseus_update', kwargs={'pk': self.pk})

    

    def get_delete_url(self):

        return reverse('adminapp:whychooseus_delete', kwargs={'pk': self.pk})



class FoundationalSkills(BaseModel):

    text = models.TextField(null=True,blank=True)

    

    def get_update_url(self):

        return reverse('adminapp:foundationalskills_update', kwargs={'pk': self.pk})

    

    def get_delete_url(self):

        return reverse('adminapp:foundationalskills_delete', kwargs={'pk': self.pk})



class ClassTiming(BaseModel):

    day = models.CharField(max_length=255,null=True,blank=True)

    start_time = models.DateTimeField(null=True,blank=True)

    end_time = models.DateTimeField(null=True,blank=True)

    

    def get_update_url(self):

        return reverse('adminapp:classtiming_update', kwargs={'pk': self.pk})

    

    def get_delete_url(self):

        return reverse('adminapp:classtiming_delete', kwargs={'pk': self.pk})



    

class Services(BaseModel):

    title = models.CharField(max_length=255,null=True,blank=True)

    description = models.TextField(null=True,blank=True)

    icon = models.CharField(max_length=255,null=True,blank=True)

    

    def get_update_url(self):

        return reverse('adminapp:services_update', kwargs={'pk': self.pk})

    

    def get_delete_url(self):

        return reverse('adminapp:services_delete', kwargs={'pk': self.pk})

    

class Founders(BaseModel):

    name = models.CharField(max_length=255,null=True,blank=True)

    education = models.CharField(max_length=255,null=True,blank=True)

    description = models.TextField(null=True,blank=True)

    image = models.ImageField(upload_to='founders_image')

    

    def get_update_url(self):

        return reverse('adminapp:founders_update', kwargs={'pk': self.pk})

    

    def get_delete_url(self):

        return reverse('adminapp:founders_delete', kwargs={'pk': self.pk})

    

class Programs(BaseModel):
    name = models.CharField(max_length=255,null=True,blank=True)
    image = models.ImageField(upload_to='program_image',null=True,blank=True)
    description = models.TextField(null=True,blank=True)
    
    def get_update_url(self):
        return reverse('adminapp:programs_update', kwargs={'pk': self.pk})
    
    def get_delete_url(self):
        return reverse('adminapp:programs_delete', kwargs={'pk': self.pk})
    
   
class FranchiseEnquiry(BaseModel):
    image = models.ImageField(upload_to='franchise_image',null=True,blank=True)
    name = models.CharField(max_length=255,null=True,blank=True)
    location = models.TextField(null=True,blank=True)
    address = models.TextField(null=True,blank=True)
    description = models.TextField(null=True,blank=True)
    phone = models.CharField(max_length=255,null=True,blank=True)
    
    def get_update_url(self):
        return reverse('adminapp:franchiseenquiry_update', kwargs={'pk': self.pk})
    
    def get_delete_url(self):
        return reverse('adminapp:franchiseenquiry_delete', kwargs={'pk': self.pk})
    