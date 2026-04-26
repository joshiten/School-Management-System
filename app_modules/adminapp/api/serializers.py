from rest_framework import serializers
from app_modules.adminapp import models
from django.contrib.auth import get_user_model


class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model = models.User
        fields = "__all__"

class BreakfasrtSerializer(serializers.ModelSerializer):
    class Meta:
        model = models.BreakFast
        fields = "__all__"
        
class LunchSerializer(serializers.ModelSerializer):
    class Meta:
        model = models.Lunch
        fields = "__all__"
        
class SnacksSerializer(serializers.ModelSerializer):
    class Meta:
        model = models.Snacks
        fields = "__all__"
        
class HolidaysSerializer(serializers.ModelSerializer):
    class Meta:
        model = models.Holidays
        fields = "__all__"
        
class EventsSerializer(serializers.ModelSerializer):
    class Meta:
        model = models.Events
        fields = "__all__"
        
class CourseSerializer(serializers.ModelSerializer):
    class Meta:
        model = models.Course
        fields = "__all__"
        
class StandardSerializer(serializers.ModelSerializer):
    class Meta:
        model = models.Standard
        fields = "__all__"
        
class NationalitySerializer(serializers.ModelSerializer):
    class Meta:
        model = models.Nationality
        fields = "__all__"
        
class CasteSerializer(serializers.ModelSerializer):
    class Meta:
        model = models.Caste
        fields = "__all__"
        
class ReligionSerializer(serializers.ModelSerializer):
    class Meta:
        model = models.Religion
        fields = "__all__"
        
class StudentHouseSerializer(serializers.ModelSerializer):
    class Meta:
        model = models.StudentHouse
        fields = "__all__"
        
class BloodGroupSerializer(serializers.ModelSerializer):
    class Meta:
        model = models.BloodGroup
        fields = "__all__"
        
class DesignationSerializer(serializers.ModelSerializer):
    class Meta:
        model = models.Designation
        fields = "__all__"
        
class AssignmentSerializer(serializers.ModelSerializer):
    class Meta:
        model = models.Assignment
        fields = "__all__"
        
class WorksheetSerializer(serializers.ModelSerializer):
    class Meta:
        model = models.Worksheet
        fields = "__all__"
        
class FeedbackSerializer(serializers.ModelSerializer):
    class Meta:
        model = models.Feedback
        fields = "__all__"
        
class StaffSerializer(serializers.ModelSerializer):
    class Meta:
        model = models.Staff
        fields = "__all__"
        
class AdmissionEnquirySerializer(serializers.ModelSerializer):
    class Meta:
        model = models.AdmissionEnquiry
        fields = "__all__"
        
class AdmissionEnquiryInlineSerializer(serializers.ModelSerializer):
    class Meta:
        model = models.AdmissionEnquiryInline
        fields = "__all__"
        
