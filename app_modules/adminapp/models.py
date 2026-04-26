from django.db import models

from django.contrib.auth.models import AbstractUser

from app_modules.base.models import BaseModel

from django.core.exceptions import ValidationError

from datetime import timedelta

from django.urls import reverse

from app_modules.adminapp.validators import validate_image_file_size
# Create your models here.





    

class UserVisit(BaseModel):

    ip_address = models.GenericIPAddressField()

    user_agent = models.TextField()

    referrer = models.TextField()

    visit_count = models.PositiveIntegerField(default=1)  

    timestamp = models.DateTimeField(auto_now=True)

    

    class Meta:

        unique_together = ('ip_address', 'user_agent') 

        

    def __str__(self):

        return f'{self.ip_address} - {self.user_agent} (Visits: {self.visit_count})'



class User(AbstractUser):

    phone = models.CharField(max_length=15,null=True,blank=True)

    
class Meal(BaseModel):
    name = models.CharField(max_length=255,null=True,blank=True)
    image = models.ImageField(upload_to='meal_images',null=True,blank=True)
    
    def __str__(self):
        return self.name
    

class BreakFast(BaseModel):

    name = models.CharField(max_length=255,null=True,blank=True)

    date = models.DateTimeField(null=True,blank=True)

    description = models.TextField(null=True,blank=True)

    

    def __str__(self):

        return self.name

    def get_update_url(self):

        return reverse('adminapp:breakfast_update', kwargs={'pk': self.pk})

    

    def get_delete_url(self):

        return reverse('adminapp:breakfast_delete', kwargs={'pk': self.pk})

    

class Snacks(BaseModel):

    name = models.CharField(max_length=255,null=True,blank=True)

    date = models.DateTimeField(null=True,blank=True)

    description = models.TextField(null=True,blank=True)

    

    def __str__(self):

        return self.name

    def get_update_url(self):

        return reverse('adminapp:snacks_update', kwargs={'pk': self.pk})

    

    def get_delete_url(self):

        return reverse('adminapp:snacks_delete', kwargs={'pk': self.pk})

    

class Lunch(BaseModel):

    name = models.CharField(max_length=255,null=True,blank=True)

    date = models.DateTimeField(null=True,blank=True)

    description = models.TextField(null=True,blank=True)

    

    def __str__(self):

        return self.name

    def get_update_url(self):

        return reverse('adminapp:lunch_update', kwargs={'pk': self.pk})

    

    def get_delete_url(self):

        return reverse('adminapp:lunch_delete', kwargs={'pk': self.pk})

    

class LunchInline(BaseModel):

    lunch = models.ForeignKey(Lunch,on_delete=models.CASCADE,related_name='lunch_menu',null=True,blank=True)

    name = models.CharField(max_length=255,null=True,blank=True)

    description = models.TextField(null=True,blank=True)

    

    

class Holidays(BaseModel):

    name = models.CharField(max_length=255,null=True,blank=True)

    date = models.DateTimeField(null=True,blank=True)

    description = models.TextField(null=True,blank=True)

    

    def __str__(self):

        return self.name

    def get_update_url(self):

        return reverse('adminapp:holiday_update', kwargs={'pk': self.pk})

    

    def get_delete_url(self):

        return reverse('adminapp:holiday_delete', kwargs={'pk': self.pk})

    

class Events(BaseModel):

    name = models.CharField(max_length=255,null=True,blank=True)

    date = models.DateTimeField(null=True,blank=True)

    start_time = models.TimeField(null=True,blank=True)

    end_time = models.TimeField(null=True,blank=True)

    location = models.CharField(max_length=255,default="At School",null=True,blank=True)

    image = models.ImageField(upload_to='event_image',null=True,blank=True)

    description = models.TextField(null=True,blank=True)

    

    def __str__(self):

        return self.name

    def get_update_url(self):

        return reverse('adminapp:event_update', kwargs={'pk': self.pk})

    

    def get_delete_url(self):

        return reverse('adminapp:event_delete', kwargs={'pk': self.pk})



class Course(BaseModel):

    name = models.CharField(max_length=255,null=True,blank=True)

    

    def __str__(self):

        return self.name

    def get_update_url(self):

        return reverse('adminapp:course_update', kwargs={'pk': self.pk})

    

    def get_delete_url(self):

        return reverse('adminapp:event_delete', kwargs={'pk': self.pk})



class Standard(BaseModel):

    name = models.CharField(max_length=255,null=True,blank=True)

    

    def __str__(self):

        return self.name

    def get_update_url(self):

        return reverse('adminapp:standard_update', kwargs={'pk': self.pk})

    

    def get_delete_url(self):

        return reverse('adminapp:event_delete', kwargs={'pk': self.pk})



class Nationality(BaseModel):

    name = models.CharField(max_length=255,null=True,blank=True)

    

    def __str__(self):

        return self.name

    def get_update_url(self):

        return reverse('adminapp:nationality_update', kwargs={'pk': self.pk})

    

    def get_delete_url(self):

        return reverse('adminapp:nationality_delete', kwargs={'pk': self.pk})



class Caste(BaseModel):

    name = models.CharField(max_length=255,null=True,blank=True)

    

    def __str__(self):

        return self.name

    def get_update_url(self):

        return reverse('adminapp:caste_update', kwargs={'pk': self.pk})

    

    def get_delete_url(self):

        return reverse('adminapp:caste_delete', kwargs={'pk': self.pk})

    

class Religion(BaseModel):

    name = models.CharField(max_length=255,null=True,blank=True)

    

    def __str__(self):

        return self.name

    def get_update_url(self):

        return reverse('adminapp:religion_update', kwargs={'pk': self.pk})

    

    def get_delete_url(self):

        return reverse('adminapp:religion_delete', kwargs={'pk': self.pk})

    

class StudentHouse(BaseModel):

    name = models.CharField(max_length=255,null=True,blank=True)

    

    def __str__(self):

        return self.name

    def get_update_url(self):

        return reverse('adminapp:studenthouse_update', kwargs={'pk': self.pk})

    

    def get_delete_url(self):

        return reverse('adminapp:studenthouse_delete', kwargs={'pk': self.pk})

    

class BloodGroup(BaseModel):

    name = models.CharField(max_length=255,null=True,blank=True) 

    

    def __str__(self):

        return self.name

    def get_update_url(self):

        return reverse('adminapp:bloodgroup_update', kwargs={'pk': self.pk})

    

    def get_delete_url(self):

        return reverse('adminapp:bloodgroup_delete', kwargs={'pk': self.pk})

    

class Designation(BaseModel):

    name = models.CharField(max_length=255,null=True,blank=True) 

    

    def __str__(self):

        return self.name

    def get_update_url(self):

        return reverse('adminapp:designation_update', kwargs={'pk': self.pk})

    

    def get_delete_url(self):

        return reverse('adminapp:designation_delete', kwargs={'pk': self.pk})

    

class Position(BaseModel):

    name = models.CharField(max_length=255,null=True,blank=True)

    

    def __str__(self):

        return self.name

    def get_update_url(self):

        return reverse('adminapp:position_update', kwargs={'pk': self.pk})

    

    def get_delete_url(self):

        return reverse('adminapp:position_delete', kwargs={'pk': self.pk})

    

class Assignment(BaseModel):

    name = models.CharField(max_length=255,null=True,blank=True)

    standard = models.ForeignKey(Standard,on_delete=models.CASCADE,null=True,blank=True)

    course = models.ForeignKey(Course,on_delete=models.CASCADE,null=True,blank=True)

    date = models.DateTimeField(null=True,blank=True)

    due_date = models.DateTimeField(null=True,blank=True)

    description = models.TextField(null=True,blank=True)

    

    def get_update_url(self):

        return reverse('adminapp:assignment_update', kwargs={'pk': self.pk})

    

    def get_delete_url(self):

        return reverse('adminapp:assignment_delete', kwargs={'pk': self.pk})



class AssignmentDocument(models.Model):

    assignment = models.ForeignKey(Assignment, related_name='documents', on_delete=models.CASCADE)

    document = models.FileField(upload_to='Assignment_documents/')

    

    def __str__(self):

        return f"Document for {self.assignment.name}"

    

class Worksheet(BaseModel):

    name = models.CharField(max_length=255,null=True,blank=True)

    standard = models.ForeignKey(Standard,on_delete=models.CASCADE,null=True,blank=True)

    course = models.ForeignKey(Course,on_delete=models.CASCADE,null=True,blank=True)

    date = models.DateTimeField(null=True,blank=True)

    document = models.FileField(upload_to='Worksheet_document',null=True,blank=True)

    description = models.TextField(null=True,blank=True)

    

    def get_update_url(self):

        return reverse('adminapp:worksheet_update', kwargs={'pk': self.pk})

    

    def get_delete_url(self):

        return reverse('adminapp:worksheet_delete', kwargs={'pk': self.pk})

    

class Feedback(BaseModel):  

    user = models.ForeignKey(User,on_delete=models.CASCADE,null=True,blank=True,related_name='user_feedback')

    name = models.CharField(max_length=255,null=True,blank=True) 

    type = models.CharField(max_length=255,null=True,blank=True)

    date = models.DateTimeField(auto_now_add=True)

    document = models.FileField(upload_to='feedback_document',null=True,blank=True)

    description = models.TextField(null=True,blank=True)

    

    

class Messages(BaseModel):

    from_user = models.ForeignKey(User,on_delete=models.CASCADE,related_name='from_message')

    to_user = models.ForeignKey(User,on_delete=models.CASCADE,related_name='to_message')

    name = models.CharField(max_length=255,null=True,blank=True)

    message = models.TextField(null=True,blank=True)

    is_seen = models.BooleanField(default=False)

    

    

class Staff(BaseModel):

    staff_code = models.BigIntegerField(null=True,blank=True)

    first_name = models.CharField(max_length=255,null=True,blank=True) 

    last_name = models.CharField(max_length=255,null=True,blank=True) 

    image = models.ImageField(upload_to='staff_image',null=True,blank=True) 

    aadhar_image = models.ImageField(upload_to='staff_aadhar',null=True,blank=True)

    degree_image = models.ImageField(upload_to='staff_degree',null=True,blank=True)

    phone = models.BigIntegerField(null=True,blank=True)

    phone2 = models.BigIntegerField(null=True,blank=True)

    email = models.EmailField(null=True,blank=True)

    father_name = models.CharField(max_length=255,null=True,blank=True)

    mother_name = models.CharField(max_length=255,null=True,blank=True)

    birthdate = models.DateTimeField(null=True,blank=True)

    education = models.CharField(max_length=255,null=True,blank=True)

    joiningdate = models.DateTimeField(null=True,blank=True) 

    maritial_status = models.CharField(max_length=255,null=True,blank=True)

    is_permanent = models.BooleanField(default=True)

    address = models.TextField(null=True,blank=True)

    temp_address = models.TextField(null=True,blank=True)

    nationality = models.ForeignKey(Nationality,on_delete=models.CASCADE,null=True,blank=True)

    caste = models.ForeignKey(Caste,on_delete=models.CASCADE,null=True,blank=True)

    religion = models.ForeignKey(Religion,on_delete=models.CASCADE,null=True,blank=True)

    bloodgroup = models.ForeignKey(BloodGroup,on_delete=models.CASCADE,null=True,blank=True)

    designation = models.ForeignKey(Designation,on_delete=models.CASCADE,null=True,blank=True) 

    position = models.ForeignKey(Position,on_delete=models.CASCADE,null=True,blank=True)

    is_registered = models.BooleanField(default=False)

    

    @staticmethod

    def get_next_staff_code():

        last_staff = Staff.objects.last()

        if last_staff:

            return last_staff.staff_code + 1

        return 1001



    def get_update_url(self):

        return reverse('adminapp:staff_update', kwargs={'pk': self.pk})

    

    def get_delete_url(self):

        return reverse('adminapp:staff_delete', kwargs={'pk': self.pk})



class AdmissionEnquiry(BaseModel):

    FATHER = 'father'

    MOTHER = 'mother'

    SPOUSE = 'spouse'

    OTHER = 'other'

    relationoption = ((FATHER,FATHER),(MOTHER,MOTHER),(SPOUSE,SPOUSE),(OTHER,OTHER))

    

    date = models.DateTimeField()

    firstguard_name = models.CharField(max_length=255)

    relation1 = models.CharField(max_length=255,choices=relationoption,default=OTHER)

    secondguard_name = models.CharField(max_length=255,null=True,blank=True)

    relation2 = models.CharField(max_length=255,choices=relationoption,default=OTHER,null=True,blank=True)

    email = models.EmailField(max_length=255)

    phone1 = models.BigIntegerField()

    phone2 = models.BigIntegerField()

    description = models.TextField(null=True,blank=True)

    status = models.CharField(max_length=255,default="open",null=True,blank=True)

    

    def get_update_url(self):

        return reverse('adminapp:admissionenquiry_update', kwargs={'pk': self.pk})

    

    def get_delete_url(self):

        return reverse('adminapp:admissionenquiry_delete', kwargs={'pk': self.pk})

    

    def get_detail_url(self):

        return reverse('adminapp:admissionenquiry_detail', kwargs={'pk': self.pk})

    

from datetime import date 

class AdmissionEnquiryInline(BaseModel):

    admission = models.ForeignKey(AdmissionEnquiry,on_delete=models.CASCADE)

    name = models.CharField(max_length=255)

    gender = models.CharField(max_length=255)

    birthdate = models.DateTimeField()

    standard = models.ForeignKey(Standard,on_delete=models.CASCADE)

    remarksinline = models.TextField(null=True,blank=True)

    

    def calculate_age(self):

        today = date.today()

        age = today.year - self.birthdate.year - ((today.month, today.day) < (self.birthdate.month, self.birthdate.day))

        return age

    



class DailyPhotosDetails(BaseModel):

    date = models.DateTimeField(null=True,blank=True)

    course = models.ForeignKey(Course,on_delete=models.CASCADE,null=True,blank=True)

    standard = models.ForeignKey(Standard,on_delete=models.CASCADE,null=True,blank=True)

    description = models.TextField(null=True,blank=True)

    

    def get_update_url(self):

        return reverse('adminapp:dailyphotos_update', kwargs={'pk': self.pk})

    

    def get_delete_url(self):

        return reverse('adminapp:dailyphotos_delete', kwargs={'pk': self.pk})

    

class DailyImages(BaseModel):

    daily_photo = models.ForeignKey(DailyPhotosDetails, related_name='images', on_delete=models.CASCADE)

    image = models.ImageField(upload_to='daily_images')

    

    

class TimeTable(BaseModel):

    date = models.DateTimeField(null=True,blank=True)

    standard = models.ForeignKey(Standard,on_delete=models.CASCADE,null=True,blank=True)

    description = models.TextField(null=True,blank=True)

    

    def get_update_url(self):

        return reverse('adminapp:timetable_update', kwargs={'pk': self.pk})

    

    def get_delete_url(self):

        return reverse('adminapp:timetable_delete', kwargs={'pk': self.pk})

    

class TimeTableInline(BaseModel):

    timetable = models.ForeignKey(TimeTable,on_delete=models.CASCADE,related_name='timetables')

    session = models.PositiveIntegerField(null=True,blank=True)

    start_time = models.TimeField(null=True,blank=True)

    end_time = models.TimeField(null=True,blank=True)

    course = models.ForeignKey(Course,on_delete=models.CASCADE,null=True,blank=True)

    indescription = models.TextField(null=True,blank=True)
    
class WeeklyTimeTable(BaseModel):
    standard = models.ForeignKey(Standard,on_delete=models.CASCADE,null=True,blank=True)
    image = models.ImageField(upload_to='weekly_timetable',null=True,blank=True)
    
   
    

class Student(BaseModel):

    user = models.ForeignKey(User,on_delete=models.SET_NULL,null=True,blank=True,related_name='student_user')

    gr_number = models.CharField(max_length=255,null=True,blank=True)

    admission_id = models.CharField(max_length=255,null=True,blank=True)

    first_name = models.CharField(max_length=255,null=True,blank=True)

    last_name = models.CharField(max_length=255,null=True,blank=True)

    standard = models.ForeignKey(Standard,on_delete=models.CASCADE,null=True,blank=True)

    image = models.ImageField(upload_to='student_image',validators=[validate_image_file_size],null=True,blank=True) 

    gender = models.CharField(max_length=255,null=True,blank=True)

    birth_date = models.DateTimeField(null=True,blank=True)

    aadhar_number = models.CharField(max_length=255,null=True,blank=True)

    aadhar_image = models.ImageField(upload_to='student_aadhar',validators=[validate_image_file_size],null=True,blank=True)

    birth_certificate = models.ImageField(upload_to='student_birthcertificate',validators=[validate_image_file_size],null=True,blank=True)

    firstparent_name = models.CharField(max_length=255,null=True,blank=True)

    firstparent_relation = models.CharField(max_length=255,null=True,blank=True)

    firstparent_occupation = models.CharField(max_length=255,null=True,blank=True)

    firstparent_email = models.CharField(max_length=255,null=True,blank=True)

    firstparent_phone = models.BigIntegerField(null=True,blank=True)

    secondparent_name = models.CharField(max_length=255,null=True,blank=True)

    secondparent_relation = models.CharField(max_length=255,null=True,blank=True)

    secondparent_occupation = models.CharField(max_length=255,null=True,blank=True)

    secondparent_email = models.CharField(max_length=255,null=True,blank=True)

    secondparent_phone = models.BigIntegerField(null=True,blank=True)

    emergency_contact = models.BigIntegerField(null=True,blank=True)

    register_date  = models.DateTimeField(null=True,blank=True)

    enquiry_date  = models.DateTimeField(auto_now_add=True,null=True,blank=True)

    address = models.TextField(null=True,blank=True) 

    remarks = models.TextField(null=True,blank=True) 

    admission_date = models.DateTimeField(null=True,blank=True)

    mother_tongue = models.CharField(max_length=255,null=True,blank=True)

    roll_number = models.BigIntegerField(null=True,blank=True)

    nationality = models.ForeignKey(Nationality,on_delete=models.CASCADE,null=True,blank=True)

    religion = models.ForeignKey(Religion,on_delete=models.CASCADE,null=True,blank=True)

    caste = models.ForeignKey(Caste,on_delete=models.CASCADE,null=True,blank=True)

    bloodgroup = models.ForeignKey(BloodGroup,on_delete=models.CASCADE,null=True,blank=True)

    is_registered = models.BooleanField(default=False)

    status = models.CharField(max_length=255,null=True,blank=True,default="open")

    is_parentlogin = models.BooleanField(default=False)

    is_new_student = models.BooleanField(default=True)    

    def get_update_url(self):

        return reverse('adminapp:student_update', kwargs={'pk': self.pk})

    

    def get_delete_url(self):

        return reverse('adminapp:student_delete', kwargs={'pk': self.pk})

    

    def get_detail_url(self):

        return reverse('adminapp:studentfeedetail_detail', kwargs={'pk': self.pk})

    

    def get_admissionupdate_url(self):

        return reverse('adminapp:admissionenquiry_update', kwargs={'pk': self.pk})

    def get_download_url(self):
        return reverse('adminapp:student_detail_download',kwargs={'pk':self.pk})

    

    def get_admissiondetail_url(self):

        return reverse('adminapp:admissionenquiry_detail', kwargs={'pk': self.pk})



class Studentinline(BaseModel):

    student = models.ForeignKey(Student,on_delete=models.CASCADE)

    health_issue = models.CharField(max_length=255,null=True,blank=True)

    



class FollowUpDetails(BaseModel):

    student = models.ForeignKey(Student,on_delete=models.CASCADE,null=True,blank=True)

    date = models.DateTimeField(null=True,blank=True)

    next_date = models.DateTimeField(null=True,blank=True)

    status = models.CharField(max_length=255,default="open",null=True,blank=True)

    remarks = models.TextField(null=True,blank=True)

    

    

class StudentLeaveRequest(BaseModel):

    user = models.ForeignKey(User,on_delete=models.CASCADE,null=True,blank=True)

    student = models.ForeignKey(Student,on_delete=models.CASCADE,null=True,blank=True)

    from_date = models.DateTimeField(null=True,blank=True)

    to_date = models.DateTimeField(null=True,blank=True)

    reason = models.TextField(null=True,blank=True)

    status = models.CharField(max_length=255,default="pending",null=True,blank=True)

    feedback = models.TextField(null=True,blank=True)

    

    def get_update_url(self):

        return reverse('adminapp:studentleaverequest_update', kwargs={'pk': self.pk})

    

    def get_delete_url(self):

        return reverse('adminapp:studentleaverequest_delete', kwargs={'pk': self.pk})

    

    def get_detail_url(self):

        return reverse('adminapp:studentleaverequest_detail', kwargs={'pk': self.pk})



    def clean(self):

        if self.from_date and self.to_date:

            if self.from_date > self.to_date:

                raise ValidationError("The from_date must be before the to_date.")

        super().clean()

    

    def get_days(self):

        if self.from_date and self.to_date:

            day_count = 0

            current_date = self.from_date

            

            while current_date <= self.to_date:

                if current_date.weekday() != 6: 

                    day_count += 1

                current_date += timedelta(days=1)

            return day_count

        return 0 

    

class Syllabus(BaseModel):

    date = models.DateTimeField(null=True,blank=True)

    standard = models.ForeignKey(Standard,on_delete=models.CASCADE,null=True,blank=True)

    description = models.TextField(null=True,blank=True)

    

    def get_update_url(self):

        return reverse('adminapp:syllabus_update', kwargs={'pk': self.pk})

    

    def get_delete_url(self):

        return reverse('adminapp:syllabus_delete', kwargs={'pk': self.pk})

        

class SyllabusInline(BaseModel):

    syllabus = models.ForeignKey(Syllabus,on_delete=models.CASCADE,related_name='syllabus_inline')

    course = models.ForeignKey(Course,on_delete=models.CASCADE,null=True,blank=True)

    month = models.CharField(max_length=255,null=True,blank=True)

    topic = models.CharField(max_length=255,null=True,blank=True)

    description = models.TextField(null=True,blank=True)

    

    

class BasicFee(BaseModel):

    name = models.CharField(max_length=255,null=True,blank=True)

    standard = models.ForeignKey(Standard,on_delete=models.CASCADE,null=True,blank=True)

    term = models.CharField(max_length=255,null=True,blank=True)
    
    for_new_student = models.BooleanField(default=True)

    admission_fee = models.PositiveBigIntegerField(null=True,blank=True)

    caution_fee = models.PositiveBigIntegerField(null=True,blank=True)

    stationary_fee = models.PositiveBigIntegerField(null=True,blank=True)

    tution_fee = models.PositiveBigIntegerField(null=True,blank=True)

    function_fee = models.PositiveBigIntegerField(null=True,blank=True)

    camp_fee = models.PositiveBigIntegerField(null=True,blank=True)

    sports_fee = models.PositiveBigIntegerField(null=True,blank=True)

    transport_fee = models.PositiveBigIntegerField(null=True,blank=True)

    lunch_fee = models.PositiveBigIntegerField(null=True,blank=True)
    
    other_fee = models.PositiveBigIntegerField(null=True,blank=True)

    late_charge = models.PositiveIntegerField(null=True,blank=True)

    total_fee = models.PositiveBigIntegerField(null=True,blank=True)

    class Meta:
        unique_together = ('standard','term','for_new_student')

    def save(self, *args, **kwargs):

        self.total_fee = sum([

            self.admission_fee or 0,

            self.caution_fee or 0,

            self.stationary_fee or 0,

            self.tution_fee or 0,

            self.function_fee or 0,

            self.camp_fee or 0,

            self.sports_fee or 0,

            self.transport_fee or 0,

            self.lunch_fee or 0,

            self.late_charge or 0

        ])

        super().save(*args, **kwargs)

        

    def get_update_url(self):

        return reverse('adminapp:basicfee_update', kwargs={'pk': self.pk})

    

    def get_delete_url(self):

        return reverse('adminapp:basicfee_delete', kwargs={'pk': self.pk})

    

class BasicFeeInline(BaseModel):

    basicfee = models.ForeignKey(BasicFee,on_delete=models.CASCADE,related_name='basicfee_detail')

    name = models.CharField(max_length=255,null=True,blank=True)

    amount = models.PositiveIntegerField(null=True,blank=True)

    

class StudentFeeDetail(BaseModel):

    student = models.ForeignKey(Student,on_delete=models.CASCADE)

    basicfee = models.ForeignKey(BasicFee,on_delete=models.CASCADE,null=True,blank=True)

    is_paid = models.BooleanField(default=False)

    is_late = models.BooleanField(default=False)

    pay_mode = models.CharField(max_length=255,null=True,blank=True)

    description = models.TextField(null=True,blank=True)

    status = models.CharField(max_length=255,default="Pending",null=True,blank=True)

    

 

class IDCardTemplate(BaseModel):

    name = models.CharField(max_length=255,null=True,blank=True)

    width = models.BigIntegerField(null=True,blank=True) 

    height = models.BigIntegerField(null=True,blank=True) 

    background_image = models.ImageField(upload_to='idcard_background',null=True,blank=True)

    

    

class StudentAttendance(BaseModel):

    student = models.ForeignKey(Student,on_delete=models.CASCADE)

    date = models.DateTimeField(null=True,blank=True)

    status = models.CharField(max_length=255,default="absent",null=True,blank=True)

    remark = models.TextField(null=True,blank=True)

    





class BasicDetails(BaseModel):

    name = models.CharField(max_length=255,null=True,blank=True)

    email = models.EmailField(max_length=255,null=True,blank=True)

    phone = models.BigIntegerField(null=True,blank=True)

    phone2 = models.BigIntegerField(null=True,blank=True)

    facebook_url = models.URLField(null=True,blank=True)

    twitter_url = models.URLField(null=True,blank=True)

    instagram_url = models.URLField(null=True,blank=True)

    linkedin_url = models.URLField(null=True,blank=True)

    address = models.TextField(null=True,blank=True)

    about = models.TextField(null=True,blank=True)

    map_link = models.TextField(null=True,blank=True)

    

    

class NewsLetter(BaseModel):

    # user = models.ForeignKey(User,on_delete=models.CASCADE)

    email = models.EmailField(max_length=255,null=True,blank=True)

    

class BasicImages(BaseModel):

    image1 = models.ImageField(upload_to='basic_images',null=True,blank=True)

    image2 = models.ImageField(upload_to='basic_images',null=True,blank=True)

    image3 = models.ImageField(upload_to='basic_images',null=True,blank=True)

    image4 = models.ImageField(upload_to='basic_images',null=True,blank=True)

    image5 = models.ImageField(upload_to='basic_images',null=True,blank=True)

    image6 = models.ImageField(upload_to='basic_images',null=True,blank=True)

    

    

class Blog(BaseModel):

    staff = models.ForeignKey(Staff,on_delete=models.CASCADE)

    title = models.CharField(max_length=255,null=True,blank=True)

    image = models.ImageField(upload_to='blog_image',null=True,blank=True)

    date = models.DateTimeField(null=True,blank=True)

    description = models.TextField(null=True,blank=True)

    

    def __str__(self):

        return self.title

    def get_update_url(self):

        return reverse('adminapp:blog_update', kwargs={'pk': self.pk})

    

    def get_delete_url(self):

        return reverse('adminapp:blog_delete', kwargs={'pk': self.pk})

    

class Testimonial(BaseModel):

    name = models.CharField(max_length=255,null=True,blank=True)

    occupation = models.CharField(max_length=255,null=True,blank=True)

    image = models.ImageField(upload_to='testimonial_image',null=True,blank=True)

    description = models.TextField(null=True,blank=True)

    

    def get_update_url(self):

        return reverse('adminapp:testimonial_update', kwargs={'pk': self.pk})

    

    def get_delete_url(self):

        return reverse('adminapp:testimonial_delete', kwargs={'pk': self.pk})

    

class TestimonialVideo(BaseModel):

    name = models.CharField(max_length=255,null=True,blank=True)

    video = models.CharField(max_length=255,null=True,blank=True)

    image = models.ImageField(upload_to='testimonialvideo_image',null=True,blank=True)

    

    def get_update_url(self):

        return reverse('adminapp:testimonialvideo_update', kwargs={'pk': self.pk})

    

    def get_delete_url(self):

        return reverse('adminapp:testimonialvideo_delete', kwargs={'pk': self.pk})

    