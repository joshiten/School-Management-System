from django.contrib import admin
from app_modules.adminapp import models
# Register your models here.


admin.site.register(models.UserVisit)
admin.site.register(models.BasicFee)
admin.site.register(models.User)
admin.site.register(models.BreakFast)
admin.site.register(models.Snacks)
admin.site.register(models.Lunch)
admin.site.register(models.LunchInline)
admin.site.register(models.Holidays)
admin.site.register(models.Events)
admin.site.register(models.Course)
admin.site.register(models.Standard)
admin.site.register(models.Nationality)
admin.site.register(models.Caste)
admin.site.register(models.Religion)
admin.site.register(models.StudentHouse)
admin.site.register(models.BloodGroup)
admin.site.register(models.Designation)
admin.site.register(models.Assignment)
admin.site.register(models.AssignmentDocument)
admin.site.register(models.Worksheet)
admin.site.register(models.Feedback)
admin.site.register(models.Messages)
admin.site.register(models.Staff)
admin.site.register(models.AdmissionEnquiry)
admin.site.register(models.AdmissionEnquiryInline)
admin.site.register(models.FollowUpDetails)
admin.site.register(models.DailyPhotosDetails)
admin.site.register(models.DailyImages)
admin.site.register(models.TimeTable)
admin.site.register(models.TimeTableInline)
admin.site.register(models.Student)
admin.site.register(models.Studentinline)
admin.site.register(models.StudentLeaveRequest)

admin.site.register(models.Syllabus)
admin.site.register(models.SyllabusInline)

admin.site.register(models.StudentFeeDetail)
admin.site.register(models.StudentAttendance)

admin.site.register(models.BasicDetails)
admin.site.register(models.NewsLetter)
admin.site.register(models.BasicImages)

admin.site.register(models.Blog)
admin.site.register(models.Testimonial)
admin.site.register(models.TestimonialVideo)


