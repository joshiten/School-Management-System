from rest_framework import serializers

from app_modules.adminapp import models

from django.conf import settings





class ForgotPasswordSerializer(serializers.Serializer):

    email = serializers.EmailField()

    



class ResetPasswordSerializer(serializers.Serializer):

    new_password = serializers.CharField(write_only=True)

    new_password_confirm = serializers.CharField(write_only=True)



    def validate(self, data):

        if data['new_password'] != data['new_password_confirm']:

            raise serializers.ValidationError("Passwords do not match.")

        return data  

        

        

class DailyPhotos(serializers.ModelSerializer):

    class Meta:

        model = models.DailyImages

        fields = ['image']

        

    def get_image(self, obj):

        request = self.context.get('request')

        if request:

            base_url = request.build_absolute_uri('/')

            return f"{base_url}{obj.image.url}"

        return obj.image.url

        

class DailyPhotosSerializer(serializers.ModelSerializer):

    images = DailyPhotos(many=True)

    class Meta:

        model = models.DailyPhotosDetails

        fields = ['date','course','standard','description','images']

        

class TimeTableInlineSerializer(serializers.ModelSerializer):

    class Meta:

        model = models.TimeTableInline

        fields = ['session', 'start_time', 'end_time', 'course']

        

class TimeTableSerializer(serializers.ModelSerializer):

    timetables = TimeTableInlineSerializer(many=True)

    class Meta:

        model = models.TimeTable

        fields =  ['date', 'standard', 'description', 'timetables']

class WeeklyTimeTableSerializer(serializers.Serializer):
    class Meta:
        model = models.WeeklyTimeTable
        fields = ['image']
        
    def to_representation(self, instance):
        rep = super().to_representation(instance)
        request = self.context.get('request')
        if instance.image and request:
            rep['image'] = request.build_absolute_uri(instance.image.url)
        return rep
        

class AttendanceSerializer(serializers.ModelSerializer):

    class Meta:

        model = models.StudentAttendance

        fields = ['date','status','remark']


class MealSerializer(serializers.ModelSerializer):

    class Meta:

        model = models.Meal

        fields = ['name','image']
        
    def get_image(self, obj):
        request = self.context.get('request')
        if obj.image and hasattr(obj.image, 'url'):
            return request.build_absolute_uri(obj.image.url)
        return None

class BreakfastSerializer(serializers.ModelSerializer):

    class Meta:

        model = models.BreakFast

        fields = ['date','name','description']

        

class LunchSerializer(serializers.ModelSerializer):

    class Meta:

        model = models.Lunch

        fields = ['date','name','description']

        

class SnacksSerializer(serializers.ModelSerializer):

    class Meta:

        model = models.Snacks

        fields = ['date','name','description']

        

class EventSerializer(serializers.ModelSerializer):

    image_url = serializers.SerializerMethodField()

    class Meta:

        model = models.Events

        fields = ['date','name','description','image_url']

        

    def get_image_url(self, obj):

        if obj.image:

            request = self.context.get('request')  

            return request.build_absolute_uri(obj.image.url)  

        return None

        

class HolidaySerializer(serializers.ModelSerializer):

    class Meta:

        model = models.Holidays

        fields = ['date','name','description']

        



class AssignmentSerializer(serializers.ModelSerializer):

    documents = serializers.SerializerMethodField()

    class Meta:

        model = models.Assignment

        fields = ['date','name','due_date','standard','course','documents','description']

        

    def get_documents(self, obj):

        request = self.context.get('request')

        if request:

            return [request.build_absolute_uri(document.document.url) for document in obj.documents.all()]

        return []

    

        

class WorksheetSerializer(serializers.ModelSerializer):

    document = serializers.SerializerMethodField()

    class Meta:

        model = models.Worksheet

        fields = ['date','name','standard','course','document','description']

        

    def get_document(self, obj):

        request = self.context.get('request')

        if request and obj.document:

            return request.build_absolute_uri(obj.document.url)  

        return None

        

class SyllabusInlineSerializer(serializers.ModelSerializer):

    class Meta:

        model = models.SyllabusInline

        fields = ['course','month','topic','description']

        

        

class SyllabusSerializer(serializers.ModelSerializer):

    syllabus_inline = SyllabusInlineSerializer(many=True)

    

    class Meta:

        model = models.Syllabus

        fields = ['date','standard','description','syllabus_inline']

        

        

class ParentMessageSerializer(serializers.ModelSerializer):

    class Meta:

        model = models.Messages

        fields = "__all__"

        

class ParentFeedbackSerializer(serializers.ModelSerializer):

    class Meta:

        model = models.Feedback

        fields = "__all__"

        

class StudentLeaveSerializer(serializers.ModelSerializer):

    class Meta:

        model = models.StudentLeaveRequest

        fields = "__all__"

      

class StudentFeeDetailSerializer(serializers.ModelSerializer):

    class Meta:

        model = models.StudentFeeDetail

        fields = "__all__" 

       

class StudentProfileSerializer(serializers.ModelSerializer):

    first_parent_name = serializers.CharField(source='firstparent_name')

    first_parent_relation = serializers.CharField(source='firstparent_relation')

    first_parent_occupation = serializers.CharField(source='firstparent_occupation')

    first_parent_email = serializers.CharField(source='firstparent_email')

    first_parent_phone = serializers.CharField(source='firstparent_phone')



    second_parent_name = serializers.CharField(source='secondparent_name')

    second_parent_relation = serializers.CharField(source='secondparent_relation')

    second_parent_occupation = serializers.CharField(source='secondparent_occupation')

    second_parent_email = serializers.CharField(source='secondparent_email')

    second_parent_phone = serializers.CharField(source='secondparent_phone')

    username = serializers.CharField(source='user.username')

    image = serializers.SerializerMethodField()

    

    standard = serializers.CharField(source='standard.name', read_only=True) 

    nationality = serializers.CharField(source='nationality.name', read_only=True)  

    religion = serializers.CharField(source='religion.name', read_only=True) 

    caste = serializers.CharField(source='caste.name', read_only=True) 

    bloodgroup = serializers.CharField(source='bloodgroup.name', read_only=True)  

    house = serializers.CharField(source='house.name', read_only=True)  

    

    class Meta:

        model = models.Student

        fields = [ 

            'admission_id', 'first_name', 'last_name', 'standard', 'image', 'gender', 'birth_date',

            'aadhar_number', 'first_parent_name', 'first_parent_relation',

            'first_parent_occupation', 'first_parent_email', 'first_parent_phone', 'second_parent_name', 

            'second_parent_relation', 'second_parent_occupation', 'second_parent_email', 'second_parent_phone', 

            'emergency_contact', 'register_date', 'remarks', 'admission_date', 'mother_tongue', 

            'roll_number', 'nationality', 'religion', 'caste', 'bloodgroup', 'house', 'is_registered', 

            'is_parentlogin','username'

        ]

        

    def get_image(self, obj):

        request = self.context.get('request')

        if request and obj.image:

            base_url = request.build_absolute_uri('/')

            return f"{base_url}{obj.image.url}"

        return obj.image.url if obj.image else None

    



class StudentSerializer(serializers.ModelSerializer):
    standard = serializers.SerializerMethodField()

    class Meta:

        model = models.Student

        fields = "__all__"

    def get_standard(self,obj):
        return obj.standard.name if obj.standard else None
        

class BasicFeeSerializer(serializers.ModelSerializer):

    class Meta:

        model = models.BasicFee

        fields = "__all__" 

        

    def get_total_fee(self, obj):

        total_fee = sum([

            obj.admission_fee or 0,

            obj.caution_fee or 0,

            obj.stationary_fee or 0,

            obj.tution_fee or 0,

            obj.function_fee or 0,

            obj.late_charge or 0

        ])

        return total_fee

    

class StudentFeeDetailSerializer(serializers.ModelSerializer):

    # student = StudentSerializer() 

    # basicfee = BasicFeeSerializer()

    class Meta:

        model = models.StudentFeeDetail

        fields = "__all__"