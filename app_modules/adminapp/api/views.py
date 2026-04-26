from app_modules.adminapp.api import serializers
from app_modules.base.viewset import BaseViewSet
from app_modules.adminapp import models
from django.db.models import Q
from rest_framework.response import Response
from rest_framework.views import APIView

from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from rest_framework.permissions import IsAuthenticated
from rest_framework.authentication import TokenAuthentication
from django.contrib.auth import authenticate, login, logout
from rest_framework.authtoken.models import Token
from rest_framework.generics import CreateAPIView
from rest_framework.decorators import api_view
from django.conf import settings
from django.core.mail import send_mail



class AdminLoginViewSet(APIView):
    def post(self, request, *args, **kwargs):
        username = request.data.get('username')
        password = request.data.get('password')
        print("username pehle :",username)
        print("password pehle:",password)
        user = authenticate(username=username, password=password)
        print("user 1 :",user)
        if user:
            print("username 2 :",username)
            print("password 2:",password)
            login(request, user)
            token, created = Token.objects.get_or_create(user=user)
           
            return Response({"message": "Login successful", "token": token.key}, status=status.HTTP_200_OK)
        return Response({"error": "Invalid credentials"}, status=status.HTTP_401_UNAUTHORIZED)


class AdminLogoutViewSet(APIView):
    authentication_classes = [TokenAuthentication]
    permission_classes = [IsAuthenticated]

    def post(self, request, *args, **kwargs):
        request.user.auth_token.delete()
        logout(request)
        return Response({"message": "Logout successful"}, status=status.HTTP_200_OK)


class AdminRegisterViewSet(CreateAPIView):
    queryset = models.User.objects.all()
    serializer_class = serializers.UserSerializer

    def post(self, request, *args, **kwargs):
        serializer = self.get_serializer(data=request.data)
        if serializer.is_valid():
            user = serializer.save()
            token = Token.objects.create(user=user)
            return Response({"message": "User registered successfully", "token": token.key}, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class AdminForgotPasswordViewSet(APIView):
    def post(self, request, *args, **kwargs):
        email = request.data.get('email')
        if email:
            try:
                user = models.User.objects.get(email=email)
                subject = "Password Reset Link"
                message = f"Hello {user.username}, click the link below to reset your password."
                from_email = settings.EMAIL_HOST_USER
                recipient_list = [email]
                send_mail(subject, message, from_email, recipient_list)
                return Response({"message": "Password reset email sent"}, status=status.HTTP_200_OK)
            except models.User.DoesNotExist:
                return Response({"error": "User with this email does not exist"}, status=status.HTTP_404_NOT_FOUND)


class AdminResetPasswordViewSet(APIView):
    def post(self, request, *args, **kwargs):
        email = request.data.get('email')
        password = request.data.get('password')
        confirm_password = request.data.get('confirm_password')

        if password != confirm_password:
            return Response({"error": "Passwords do not match"}, status=status.HTTP_400_BAD_REQUEST)

        try:
            user = models.User.objects.get(email=email)
            user.set_password(password)
            user.save()
            return Response({"message": "Password reset successful"}, status=status.HTTP_200_OK)
        except models.User.DoesNotExist:
            return Response({"error": "User with this email does not exist"}, status=status.HTTP_404_NOT_FOUND)


# ------------------------

class UserIndexViewSet(APIView):
    """
    API View to serve the admin index.
    """
    def get(self, request):
        data = {"message": "Welcome to the Admin Index"}
        return Response(data)
    

class LunchViewSet(BaseViewSet):
        
    serializer_class = serializers.LunchSerializer
    model_class = models.Lunch
    
    def get_dynamic_filters(self):
        filters = Q()
        name = self.request.query_params.get("name")
        if name:
            filters &= Q(name__icontains=name)
        return filters
    
    def create(self, request, *args, **kwargs):
        return super().create(request, entity_name="Lunch", *args, **kwargs)
    
    def update(self, request, *args, **kwargs):
        return super().update(request, entity_name="Lunch", *args, **kwargs)

    def destroy(self, request, *args, **kwargs):
        try:
            return super().destroy(request, *args, **kwargs)
        except Exception:
            return self.handle_not_found("Lunch")
  
# ----------------------------------------BreakFast-----------------------------
class BreakFastViewSet(BaseViewSet):
        
    serializer_class = serializers.BreakfasrtSerializer
    model_class = models.BreakFast
    
    def get_dynamic_filters(self):
        filters = Q()
        name = self.request.query_params.get("name")
        if name:
            filters &= Q(name__icontains=name)
        return filters
    
    def create(self, request, *args, **kwargs):
        return super().create(request, entity_name="BreakFast", *args, **kwargs)
    
    def update(self, request, *args, **kwargs):
        return super().update(request, entity_name="BreakFast", *args, **kwargs)

    def destroy(self, request, *args, **kwargs):
        try:
            return super().destroy(request, *args, **kwargs)
        except Exception:
            return self.handle_not_found("BreakFast")
        
# ---------------------------------------Snacks---------------------

class SnacksViewSet(BaseViewSet):
        
    serializer_class = serializers.SnacksSerializer
    model_class = models.Snacks
    
    def get_dynamic_filters(self):
        filters = Q()
        name = self.request.query_params.get("name")
        if name:
            filters &= Q(name__icontains=name)
        return filters
    
    def create(self, request, *args, **kwargs):
        return super().create(request, entity_name="Snacks", *args, **kwargs)
    
    def update(self, request, *args, **kwargs):
        return super().update(request, entity_name="Snacks", *args, **kwargs)

    def destroy(self, request, *args, **kwargs):
        try:
            return super().destroy(request, *args, **kwargs)
        except Exception:
            return self.handle_not_found("Snacks")
        
# ------------------------------------Holidays---------------------------------------------
class HolidaysViewSet(BaseViewSet):
        
    serializer_class = serializers.HolidaysSerializer
    model_class = models.Holidays
    
    def get_dynamic_filters(self):
        filters = Q()
        name = self.request.query_params.get("name")
        if name:
            filters &= Q(name__icontains=name)
        return filters
    
    def create(self, request, *args, **kwargs):
        return super().create(request, entity_name="Holidays", *args, **kwargs)
    
    def update(self, request, *args, **kwargs):
        return super().update(request, entity_name="Holidays", *args, **kwargs)

    def destroy(self, request, *args, **kwargs):
        try:
            return super().destroy(request, *args, **kwargs)
        except Exception:
            return self.handle_not_found("Holidays")
        
# ------------------------------------Events---------------------------------

class EventsViewSet(BaseViewSet):
        
    serializer_class = serializers.EventsSerializer
    model_class = models.Events
    
    def get_dynamic_filters(self):
        filters = Q()
        name = self.request.query_params.get("name")
        if name:
            filters &= Q(name__icontains=name)
        return filters
    
    def create(self, request, *args, **kwargs):
        return super().create(request, entity_name="Events", *args, **kwargs)
    
    def update(self, request, *args, **kwargs):
        return super().update(request, entity_name="Events", *args, **kwargs)

    def destroy(self, request, *args, **kwargs):
        try:
            return super().destroy(request, *args, **kwargs)
        except Exception:
            return self.handle_not_found("Events")
        
# ----------------------------Course-----------------------------------------
class CourseViewSet(BaseViewSet):
        
    serializer_class = serializers.CourseSerializer
    model_class = models.Course
    
    def get_dynamic_filters(self):
        filters = Q()
        name = self.request.query_params.get("name")
        if name:
            filters &= Q(name__icontains=name)
        return filters
    
    def create(self, request, *args, **kwargs):
        return super().create(request, entity_name="Course", *args, **kwargs)
    
    def update(self, request, *args, **kwargs):
        return super().update(request, entity_name="Course", *args, **kwargs)

    def destroy(self, request, *args, **kwargs):
        try:
            return super().destroy(request, *args, **kwargs)
        except Exception:
            return self.handle_not_found("Course")
        
# ----------------------------------------Standard---------------------------------
class StandardViewSet(BaseViewSet):
        
    serializer_class = serializers.StandardSerializer
    model_class = models.Standard
    
    def get_dynamic_filters(self):
        filters = Q()
        name = self.request.query_params.get("name")
        if name:
            filters &= Q(name__icontains=name)
        return filters
    
    def create(self, request, *args, **kwargs):
        return super().create(request, entity_name="Standard", *args, **kwargs)
    
    def update(self, request, *args, **kwargs):
        return super().update(request, entity_name="Standard", *args, **kwargs)

    def destroy(self, request, *args, **kwargs):
        try:
            return super().destroy(request, *args, **kwargs)
        except Exception:
            return self.handle_not_found("Standard")
        
# -------------------------------Nationality-----------------------------
class NationalityViewSet(BaseViewSet):
        
    serializer_class = serializers.NationalitySerializer
    model_class = models.Nationality
    
    def get_dynamic_filters(self):
        filters = Q()
        name = self.request.query_params.get("name")
        if name:
            filters &= Q(name__icontains=name)
        return filters
    
    def create(self, request, *args, **kwargs):
        return super().create(request, entity_name="Nationality", *args, **kwargs)
    
    def update(self, request, *args, **kwargs):
        return super().update(request, entity_name="Nationality", *args, **kwargs)

    def destroy(self, request, *args, **kwargs):
        try:
            return super().destroy(request, *args, **kwargs)
        except Exception:
            return self.handle_not_found("Nationality")
        
# ------------------------------Caste----------------------
class CasteViewSet(BaseViewSet):
        
    serializer_class = serializers.CasteSerializer
    model_class = models.Caste
    
    def get_dynamic_filters(self):
        filters = Q()
        name = self.request.query_params.get("name")
        if name:
            filters &= Q(name__icontains=name)
        return filters
    
    def create(self, request, *args, **kwargs):
        return super().create(request, entity_name="Caste", *args, **kwargs)
    
    def update(self, request, *args, **kwargs):
        return super().update(request, entity_name="Caste", *args, **kwargs)

    def destroy(self, request, *args, **kwargs):
        try:
            return super().destroy(request, *args, **kwargs)
        except Exception:
            return self.handle_not_found("Caste")
        
# -----------------------------------Religion-------------------------
class ReligionViewSet(BaseViewSet):
        
    serializer_class = serializers.ReligionSerializer
    model_class = models.Religion
    
    def get_dynamic_filters(self):
        filters = Q()
        name = self.request.query_params.get("name")
        if name:
            filters &= Q(name__icontains=name)
        return filters
    
    def create(self, request, *args, **kwargs):
        return super().create(request, entity_name="Religion", *args, **kwargs)
    
    def update(self, request, *args, **kwargs):
        return super().update(request, entity_name="Religion", *args, **kwargs)

    def destroy(self, request, *args, **kwargs):
        try:
            return super().destroy(request, *args, **kwargs)
        except Exception:
            return self.handle_not_found("Religion")
    
# ----------------------------------------StudentHouse----------------------------------
class StudentHouseViewSet(BaseViewSet):
        
    serializer_class = serializers.StudentHouseSerializer
    model_class = models.StudentHouse
    
    def get_dynamic_filters(self):
        filters = Q()
        name = self.request.query_params.get("name")
        if name:
            filters &= Q(name__icontains=name)
        return filters
    
    def create(self, request, *args, **kwargs):
        return super().create(request, entity_name="StudentHouse", *args, **kwargs)
    
    def update(self, request, *args, **kwargs):
        return super().update(request, entity_name="StudentHouse", *args, **kwargs)

    def destroy(self, request, *args, **kwargs):
        try:
            return super().destroy(request, *args, **kwargs)
        except Exception:
            return self.handle_not_found("StudentHouse")
        
# ---------------------------------------BloodGroup----------------------
class BloodGroupViewSet(BaseViewSet):
        
    serializer_class = serializers.BloodGroupSerializer
    model_class = models.BloodGroup
    
    def get_dynamic_filters(self):
        filters = Q()
        name = self.request.query_params.get("name")
        if name:
            filters &= Q(name__icontains=name)
        return filters
    
    def create(self, request, *args, **kwargs):
        return super().create(request, entity_name="BloodGroup", *args, **kwargs)
    
    def update(self, request, *args, **kwargs):
        return super().update(request, entity_name="BloodGroup", *args, **kwargs)

    def destroy(self, request, *args, **kwargs):
        try:
            return super().destroy(request, *args, **kwargs)
        except Exception:
            return self.handle_not_found("BloodGroup")
        
# -----------------------------------Designation---------------------------------
class DesignationViewSet(BaseViewSet):
        
    serializer_class = serializers.DesignationSerializer
    model_class = models.Designation
    
    def get_dynamic_filters(self):
        filters = Q()
        name = self.request.query_params.get("name")
        if name:
            filters &= Q(name__icontains=name)
        return filters
    
    def create(self, request, *args, **kwargs):
        return super().create(request, entity_name="Designation", *args, **kwargs)
    
    def update(self, request, *args, **kwargs):
        return super().update(request, entity_name="Designation", *args, **kwargs)

    def destroy(self, request, *args, **kwargs):
        try:
            return super().destroy(request, *args, **kwargs)
        except Exception:
            return self.handle_not_found("Designation")

# ----------------------------------Assignment------------------------------
class AssignmentViewSet(BaseViewSet):
        
    serializer_class = serializers.AssignmentSerializer
    model_class = models.Assignment
    
    def get_dynamic_filters(self):
        filters = Q()
        name = self.request.query_params.get("name")
        if name:
            filters &= Q(name__icontains=name)
        return filters
    
    def create(self, request, *args, **kwargs):
        return super().create(request, entity_name="Assignment", *args, **kwargs)
    
    def update(self, request, *args, **kwargs):
        return super().update(request, entity_name="Assignment", *args, **kwargs)

    def destroy(self, request, *args, **kwargs):
        try:
            return super().destroy(request, *args, **kwargs)
        except Exception:
            return self.handle_not_found("Assignment")
        
# -------------------------------Worksheet----------------------------------------
class WorksheetViewSet(BaseViewSet):
        
    serializer_class = serializers.WorksheetSerializer
    model_class = models.Worksheet
    
    def get_dynamic_filters(self):
        filters = Q()
        name = self.request.query_params.get("name")
        if name:
            filters &= Q(name__icontains=name)
        return filters
    
    def create(self, request, *args, **kwargs):
        return super().create(request, entity_name="Worksheet", *args, **kwargs)
    
    def update(self, request, *args, **kwargs):
        return super().update(request, entity_name="Worksheet", *args, **kwargs)

    def destroy(self, request, *args, **kwargs):
        try:
            return super().destroy(request, *args, **kwargs)
        except Exception:
            return self.handle_not_found("Worksheet")
        
# -----------------------------Feedback-----------------------------
class FeedbackViewSet(BaseViewSet):
        
    serializer_class = serializers.FeedbackSerializer
    model_class = models.Feedback
    
    def get_dynamic_filters(self):
        filters = Q()
        name = self.request.query_params.get("name")
        if name:
            filters &= Q(name__icontains=name)
        return filters
    
    def create(self, request, *args, **kwargs):
        return super().create(request, entity_name="Feedback", *args, **kwargs)
    
    def update(self, request, *args, **kwargs):
        return super().update(request, entity_name="Feedback", *args, **kwargs)

    def destroy(self, request, *args, **kwargs):
        try:
            return super().destroy(request, *args, **kwargs)
        except Exception:
            return self.handle_not_found("Feedback")
        
# --------------------------------------Staff--------------------------------------
class StaffViewSet(BaseViewSet):
        
    serializer_class = serializers.StaffSerializer
    model_class = models.Staff
    
    def get_dynamic_filters(self):
        filters = Q()
        name = self.request.query_params.get("name")
        if name:
            filters &= Q(name__icontains=name)
        return filters
    
    def create(self, request, *args, **kwargs):
        return super().create(request, entity_name="Staff", *args, **kwargs)
    
    def update(self, request, *args, **kwargs):
        return super().update(request, entity_name="Staff", *args, **kwargs)

    def destroy(self, request, *args, **kwargs):
        try:
            return super().destroy(request, *args, **kwargs)
        except Exception:
            return self.handle_not_found("Staff")
        
# --------------------------------AdmissionEnquiry---------------------------------------
class AdmissionEnquiryViewSet(BaseViewSet):
        
    serializer_class = serializers.AdmissionEnquirySerializer
    model_class = models.AdmissionEnquiry
    
    def get_dynamic_filters(self):
        filters = Q()
        name = self.request.query_params.get("name")
        if name:
            filters &= Q(name__icontains=name)
        return filters
    
    def create(self, request, *args, **kwargs):
        return super().create(request, entity_name="AdmissionEnquiry", *args, **kwargs)
    
    def update(self, request, *args, **kwargs):
        return super().update(request, entity_name="AdmissionEnquiry", *args, **kwargs)

    def destroy(self, request, *args, **kwargs):
        try:
            return super().destroy(request, *args, **kwargs)
        except Exception:
            return self.handle_not_found("AdmissionEnquiry")
        
# ---------------------------------------AdmissionEnquiryInline--------------------------
class AdmissionEnquiryInlineViewSet(BaseViewSet):
        
    serializer_class = serializers.AdmissionEnquiryInlineSerializer
    model_class = models.AdmissionEnquiryInline
    
    def get_dynamic_filters(self):
        filters = Q()
        name = self.request.query_params.get("name")
        if name:
            filters &= Q(name__icontains=name)
        return filters
    
    def create(self, request, *args, **kwargs):
        return super().create(request, entity_name="AdmissionEnquiryInline", *args, **kwargs)
    
    def update(self, request, *args, **kwargs):
        return super().update(request, entity_name="AdmissionEnquiryInline", *args, **kwargs)

    def destroy(self, request, *args, **kwargs):
        try:
            return super().destroy(request, *args, **kwargs)
        except Exception:
            return self.handle_not_found("AdmissionEnquiryInline")


