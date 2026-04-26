from app_modules.parentapp.api import serializers

from app_modules.base.viewset import BaseViewSet

from app_modules.adminapp import models

from django.db.models import Q,Sum

from rest_framework.response import Response

from rest_framework.views import APIView



from rest_framework import status

from rest_framework.permissions import IsAuthenticated

from rest_framework.authentication import TokenAuthentication

from django.contrib.auth import authenticate, login, logout

from rest_framework.authtoken.models import Token

from rest_framework.generics import CreateAPIView

from rest_framework.decorators import api_view

from django.conf import settings

from django.core.mail import send_mail

from django.views.decorators.csrf import csrf_exempt 

from django.views.decorators.csrf import csrf_exempt, ensure_csrf_cookie

from django.utils.decorators import method_decorator

from django.middleware.csrf import get_token

from django.contrib.auth.tokens import default_token_generator

# from django.urls import reverse
from rest_framework.reverse import reverse

import random

from django.contrib.auth import get_user_model

from django.template.loader import render_to_string
# from weasyprint import HTML
import os
from django.shortcuts import HttpResponse
from rest_framework.parsers import MultiPartParser, FormParser,JSONParser
from django.core.files.base import ContentFile
from django.core.files.storage import default_storage
import datetime
from io import BytesIO
from xhtml2pdf import pisa
from num2words import num2words
import base64




@method_decorator(csrf_exempt, name='dispatch') 

class ParentLoginViewSet(APIView):

    @method_decorator(ensure_csrf_cookie)  

    def get(self, request, *args, **kwargs):

        """

        Return the CSRF token in a cookie.

        """

        csrf_token = get_token(request)

        return Response(

            {"message": "CSRF token fetched successfully.","X-CSRFToken": csrf_token},

            status=status.HTTP_200_OK,

            headers={"X-CSRFToken": csrf_token}, 

        )

    def post(self, request, *args, **kwargs):

        """

        Handle parent login.

        """

        username = request.data.get('username')

        password = request.data.get('password')

        csrf_token = get_token(request)

        user = authenticate(username=username, password=password, is_staff=True)

        if user:

            login(request, user)

            try:

                student = models.Student.objects.get(user=user)

                unseen_message = models.Messages.objects.filter(to_user=user,is_seen=False).count()

                return Response({

                    "message": "Parent Login successful",

                    "username": user.username,

                    "user_id":student.user.id,

                    "csrf_token":csrf_token,

                    "parent_name": student.firstparent_name,

                    "unseen_message":unseen_message,

                }, status=status.HTTP_200_OK)

            except models.Student.DoesNotExist:

                return Response({"error": "Student not found"}, status=status.HTTP_404_NOT_FOUND)

        return Response({"error": "Invalid credentials"}, status=status.HTTP_401_UNAUTHORIZED)

    

class ParentForgotPasswordView(APIView):

    def post(self, request, *args, **kwargs):

        serializer = serializers.ForgotPasswordSerializer(data=request.data)

        if serializer.is_valid():

            email = serializer.validated_data['email']

            try:

                user = models.User.objects.get(username=email)

                pre_password = random.randint(000000,999999)

                user.set_password(str(pre_password)) 

                user.save()

                subject = "Password Reset Request"

                message = f"Hi {user.username},\n\nTo reset your password, Your new \n Username: {user.username} \n Password :{pre_password}. \n Change before it expires"

                send_mail(subject, message, settings.DEFAULT_FROM_EMAIL, [email])

                return Response({"detail": "Password reset email sent."}, status=status.HTTP_200_OK)

            

            except models.User.DoesNotExist:

                return Response({"detail": "This email is not registered, please recheck your registered email."}, status=status.HTTP_200_OK)

        

        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    

class ParentChangePasswordView(APIView):

    def post(self, request, user):

        try:

            user = get_user_model().objects.get(id=user)

            if user:

                serializer = serializers.ResetPasswordSerializer(data=request.data)

                if serializer.is_valid():

                    user.set_password(serializer.validated_data['new_password'])

                    user.save()

                    return Response({"detail": "Password has been reset successfully."}, status=status.HTTP_200_OK)

                return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

            else:

                return Response({"detail":"User not defined"})

        except user.DoesNotExist:

            return Response({"detail":"User not fetched"})

            

        except get_user_model().DoesNotExist:

            return Response({"detail": "User not found."}, status=status.HTTP_400_BAD_REQUEST)

        except Exception as e:

            return Response({"detail":str(e)}, status=status.HTTP_400_BAD_REQUEST)

            

    

# Not-Working

class ParentLogoutViewSet(APIView):

    authentication_classes = [TokenAuthentication]

    permission_classes = [IsAuthenticated]



    def post(self, request, *args, **kwargs):

        if not self.request.user.is_authenticated:

            return Response({"message": "User is not authenticated"}, status=status.HTTP_401_UNAUTHORIZED)

        

        self.request.user.auth_token.delete()

        logout(request)

        return Response({"message": "Logout successful"}, status=status.HTTP_200_OK)



class ParentIndexView(APIView):

    def get(self, request):

        data = {

            "message": "Welcome to the Admin Index",

            }

        return Response(data)

    

class ParentDailyPhotosView(APIView):

    def post(self, request):

        try:

            user = request.data.get('user')

            if not user:

                return Response({"message": "User not provided in the request"}, status=status.HTTP_400_BAD_REQUEST)

            student = models.Student.objects.get(user=user)

            images = models.DailyPhotosDetails.objects.filter(standard=student.standard)

            if not images:

                return Response({"message": "No photos found for this student's standard"}, status=status.HTTP_404_NOT_FOUND)

            serialized_images = serializers.DailyPhotosSerializer(images, many=True,context={'request':request})

            data = {

                "message": "Welcome to the Daily Photos List",

                "user":user,

                "images":serialized_images.data,

                }

            return Response(data, status=status.HTTP_200_OK)

        except models.Student.DoesNotExist:

            return Response({"message": "Student not found for the given user"}, status=status.HTTP_404_NOT_FOUND)

        

        except Exception as e:

            return Response({"message": str(e)}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)

    

class ParentFeeDetailView(APIView):

    def get(self, request):

        data = {

            "message": "Welcome to the Fee Details",

            }

        return Response(data)

    

class TimeTableDetailView(APIView):

    def post(self, request):

        try:

            user = request.data.get('user')
            if not user:
                    return Response({"message": "User not provided in the request"}, status=status.HTTP_400_BAD_REQUEST)
            student = models.Student.objects.get(user=user)
            weekly_timetable = models.WeeklyTimeTable.objects.filter(standard=student.standard).last()
            if weekly_timetable:
                serialize_weekly_timetable = serializers.WeeklyTimeTableSerializer(
                    weekly_timetable, context={'request': request}
                ).data
            else:
                serialize_weekly_timetable = None
            print(f' ==> [Line 165]: \033[38;2;36;211;253m[serialize_weekly_timetable]\033[0m({type(serialize_weekly_timetable).__name__}) = \033[38;2;184;172;207m{serialize_weekly_timetable}\033[0m')
            timetable = models.TimeTable.objects.filter(standard=student.standard).prefetch_related('timetables__course')
            serialized_timetable = serializers.TimeTableSerializer(timetable, many=True)
            data = {
                "message": "Welcome to the TimeTable",
                "timetable": serialized_timetable.data,
                "weekly_timetable":serialize_weekly_timetable,
                }

            return Response(data, status=status.HTTP_200_OK)

        except models.Student.DoesNotExist:

            return Response({"message": "Timetable not found for the given user"}, status=status.HTTP_404_NOT_FOUND)

        

        except Exception as e:

            return Response({"message": str(e)}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)

    

class AttendanceDetailView(APIView):

    def post(self, request):

        try:

            user = request.data.get('user')

            if not user:

                    return Response({"message": "User not provided in the request"}, status=status.HTTP_400_BAD_REQUEST)

            student = models.Student.objects.get(user=user)

            timetable = models.StudentAttendance.objects.filter(student=student)

            serialize_data = serializers.AttendanceSerializer(timetable,many=True)

            data = {

                "message": "Welcome to the Attendance",

                "student":student.first_name,

                "timetable": serialize_data.data,

                }

            return Response(data, status=status.HTTP_200_OK)

        except models.Student.DoesNotExist:

            return Response({"message": "Attendance not found for the given user"}, status=status.HTTP_404_NOT_FOUND)

        

        except Exception as e:

            return Response({"message": str(e)}, status=status.HTTP_500_INTERNAL_SERVER_ERROR) 



class MealDetailView(APIView):

    def get(self, request):

        try:
            meal = models.Meal.objects.first()
            
            # breakfast = models.BreakFast.objects.all()

            # lunch = models.Lunch.objects.all()

            # snacks = models.Snacks.objects.all()

            seri_meal = serializers.MealSerializer(meal,context={'request':request})
            
            # seri_breakfast = serializers.BreakfastSerializer(breakfast, many=True)

            # seri_lunch = serializers.LunchSerializer(lunch, many=True)

            # seri_snacks = serializers.SnacksSerializer(snacks, many=True)

            data = {

                "message": "Welcome to the Meal Info",

                # "breakfast":seri_breakfast.data,
                
                "meal":seri_meal.data,

                # "lunch":seri_lunch.data,

                # "snacks":seri_snacks.data,

                }

            return Response(data)
        
        except models.Meal.DoesNotExist:

            return Response({"error": "Meal data not found."}, status=status.HTTP_404_NOT_FOUND)


        # except models.BreakFast.DoesNotExist:

        #     return Response({"error": "Breakfast data not found."}, status=status.HTTP_404_NOT_FOUND)

        # except models.Lunch.DoesNotExist:

        #     return Response({"error": "Lunch data not found."}, status=status.HTTP_404_NOT_FOUND)

        # except models.Snacks.DoesNotExist:

        #     return Response({"error": "Snacks data not found."}, status=status.HTTP_404_NOT_FOUND)

        except Exception as e:

            return Response({"error": f"An unexpected error occurred: {str(e)}"}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)



class HolidayDetailView(APIView):

    def get(self, request):

        try:

            holidays = models.Holidays.objects.all()

            seri_holiday = serializers.HolidaySerializer(holidays, many=True)

            data = {

                "message": "Welcome to the Holiday Info",

                "holiday":seri_holiday.data,

                }

            return Response(data)

        except models.Holidays.DoesNotExist:

            return Response({"error":"Holiday data not found"},status=status.HTTP_404_NOT_FOUND)

        except Exception as e:

            return Response({"error": f"An unexpected error occurred: {str(e)}"}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)

    

class EventDetailView(APIView):

    def get(self, request):

        try:

            events = models.Events.objects.all()

            seri_event = serializers.EventSerializer(events, many=True,context={'request': request})

            data = {

                "message": "Welcome to the Events Info",

                "event":seri_event.data,

                }

            return Response(data)

        except models.Events.DoesNotExist:

            return Response({"error":"Events data not found"},status=status.HTTP_404_NOT_FOUND)

        except Exception as e:

            return Response({"error": f"An unexpected error occurred: {str(e)}"}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)





class AssignmentDetailView(APIView):

    def post(self, request):

        try:

            user = request.data.get('user')

            if not user:

                return Response({"message": "User not provided in the request"}, status=status.HTTP_400_BAD_REQUEST)

            student = models.Student.objects.get(user=user)

            assignment = models.Assignment.objects.filter(standard=student.standard)

            seri_assign = serializers.AssignmentSerializer(assignment, many=True,context={"request":request})

            data = {

                "message": "Welcome to the Assignment Info",

                "assignment":seri_assign.data,

                }

            return Response(data)

        except models.Student.DoesNotExist:

            return Response({"message": "Assignment not found for the given user"}, status=status.HTTP_404_NOT_FOUND)

        

        except Exception as e:

            return Response({"message": str(e)}, status=status.HTTP_500_INTERNAL_SERVER_ERROR) 

        

        

class WorksheetDetailView(APIView):

    def post(self, request):

        try:

            user = request.data.get('user')

            if not user:

                return Response({"message": "User not provided in the request"}, status=status.HTTP_400_BAD_REQUEST)

            student = models.Student.objects.get(user=user)

            worksheet = models.Worksheet.objects.filter(standard=student.standard)

            seri_worksheet = serializers.WorksheetSerializer(worksheet, many=True,context={"request":request})

            

            data = {

                "message": "Welcome to the Worksheet Info",

                "assingment":seri_worksheet.data,

                }

            return Response(data)

        except models.Student.DoesNotExist:

            return Response({"message": "Worksheet not found for the given user"}, status=status.HTTP_404_NOT_FOUND)

        

        except Exception as e:

            return Response({"message": str(e)}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)

        

    

class SyllabusDetailView(APIView):

    def post(self, request):

        try:

            user = request.data.get('user')

            if not user:

                return Response({"message": "User not provided in the request"}, status=status.HTTP_400_BAD_REQUEST)

            student = models.Student.objects.get(user=user)

            syllabus = models.Syllabus.objects.filter(standard=student.standard)

            seri_syllabus = serializers.SyllabusSerializer(syllabus, many=True)

            user_data = models.User.objects.get(id=user)

            token, created = Token.objects.get_or_create(user=user_data)

            

            data = {

                "token": token.key,

                "message": "Welcome to the Syllabus Info",

                "assingment":seri_syllabus.data,

                }

            return Response(data)

        except models.Student.DoesNotExist:

            return Response({"message": "Student not found for the given user"}, status=status.HTTP_404_NOT_FOUND)

        

        except Exception as e:

            return Response({"message": str(e)}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)

        



class ParentMessageView(BaseViewSet):

    

    serializer_class = serializers.ParentMessageSerializer

    model_class = models.Messages

    

    def get_dynamic_filters(self):

        filters = Q()

        user_data = self.request.data.get('user')

        if user_data:

            try:

                user = models.User.objects.get(id=user_data)

                filters |= Q(from_user=user)  

                filters |= Q(to_user=user)  

            except models.User.DoesNotExist:

                pass

        return filters

    

    def create(self, request, *args, **kwargs):

        return super().create(request, entity_name="Message", *args, **kwargs)

    

    def update(self, request, *args, **kwargs):

        return super().update(request, entity_name="Message", *args, **kwargs)



    def destroy(self, request, *args, **kwargs):

        try:

            return super().destroy(request, *args, **kwargs)

        except Exception:

            return self.handle_not_found("Message")





class ParentFeedbackView(BaseViewSet):

    

    serializer_class = serializers.ParentFeedbackSerializer

    model_class = models.Feedback

    

    def get_dynamic_filters(self):

        filters = Q()

        user_data = self.request.data.get('user')

        if user_data:

            try:

                user = models.User.objects.get(id=user_data)

                filters |= Q(user=user)  

            except models.User.DoesNotExist:

                pass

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





class StudentLeaveRequestView(BaseViewSet):

    

    serializer_class = serializers.StudentLeaveSerializer

    model_class = models.StudentLeaveRequest

    

    def get_dynamic_filters(self):

        filters = Q()

        user_data = self.request.data.get('user')

        if user_data:

            try:

                user = models.User.objects.get(id=user_data)

                filters |= Q(user=user)  

            except models.User.DoesNotExist:

                pass

        return filters

    

    def create(self, request, *args, **kwargs):

        return super().create(request, entity_name="Student Leave", *args, **kwargs)

        

    def update(self, request, *args, **kwargs):

        return super().update(request, entity_name="Student Leave", *args, **kwargs)



    def destroy(self, request, *args, **kwargs):

        try:

            return super().destroy(request, *args, **kwargs)

        except Exception:

            return self.handle_not_found("Student Leave")

       



class ParentProfileView(APIView):

    def post(self, request, *args, **kwargs):

        try:

            user = request.data.get('user')

            if not user:

                return Response({"message": "User not provided in the request"}, status=status.HTTP_400_BAD_REQUEST)

            student = models.Student.objects.get(user=user)

            serializer = serializers.StudentProfileSerializer(student,context={'request': request})

            data = {

                "message": "Profile View Data",

                "profile": serializer.data,  

                "user": user,

            }

            return Response(data, status=status.HTTP_200_OK)

        except models.Student.DoesNotExist:

            return Response({"message": "Student not found for the given user"}, status=status.HTTP_404_NOT_FOUND)

        except Exception as e:

            return Response({"message": str(e)}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)

        

class ParentFeeDetail(APIView):

    def post(self, request,*args,**kwargs):

        try:

            user = request.data.get('user')

            if not user:

                return Response({"message": "User not provided in the request"}, status=status.HTTP_400_BAD_REQUEST)

            student = models.Student.objects.get(user=user)
            student_serialized = serializers.StudentSerializer(student, context={'request': request})

            basic_fee_qs = models.BasicFee.objects.filter(standard=student.standard,for_new_student=student.is_new_student)
            basic_fee_serialized = serializers.BasicFeeSerializer(basic_fee_qs, many=True, context={'request': request})

            all_fee_details = models.StudentFeeDetail.objects.filter(student=student)
            paid_fee_details = all_fee_details.filter(is_paid=True)

            has_paid = paid_fee_details.exists()
            fee_detail_serialized = serializers.StudentFeeDetailSerializer(paid_fee_details, many=True, context={'request': request})
            
            student_serialized = serializers.StudentSerializer(student, context={'request': request})
            receipt_url = reverse('adminapp:receiptview', request=request)
            
            data = {

                "message": "Welcome to the Student Fee Detail Info",
                "student": student_serialized.data, 
                "has_paid": has_paid,
                "fee_detail": fee_detail_serialized.data,
                "basic_fee_info": basic_fee_serialized.data,
                "receipt_url":receipt_url,

                }

            return Response(data)

        except models.StudentFeeDetail.DoesNotExist:

            return Response({"error":"Student Fee Detail data not found"},status=status.HTTP_404_NOT_FOUND)

        except Exception as e:

            return Response({"error": f"An unexpected error occurred: {str(e)}"}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)



class GeneratePDFReceiptView(APIView):
    parser_classes = [JSONParser,MultiPartParser,FormParser]
    def post(self, request, *args, **kwargs):
        user_id = request.data.get('user_id')
        print(f' ==> [Line 915]: \033[38;2;0;243;187m[user_id]\033[0m({type(user_id).__name__}) = \033[38;2;231;190;98m{user_id}\033[0m')
        try:
            student = models.Student.objects.get(user__id=user_id)
        except models.Student.DoesNotExist:
            return Response({'message':"Student does not exist"}, status=status.HTTP_404_NOT_FOUND)
        except Exception as e:
            return Response({"message": str(e)}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)
        parent_name = request.data.get("parent_name")
        received_from = student.first_name + ' ' + student.last_name 
        gr_number = student.gr_number 
        class_name = student.standard.name 
        term = request.data.get("term") 
        try:
            basic_fee = models.BasicFee.objects.get(term=term,standard=student.standard)
        except models.BasicFee.DoesNotExist:
            return Response({'message':"Basic Fee does not exist"}, status=status.HTTP_404_NOT_FOUND)
            
        admission_fee = int(basic_fee.admission_fee) if basic_fee.admission_fee else 0
        caution_fee = int(basic_fee.caution_fee) if basic_fee.caution_fee else 0
        tution_fee = int(basic_fee.tution_fee) if basic_fee.tution_fee else 0
        function_fee = int(basic_fee.function_fee) if basic_fee.function_fee else 0
        camp_fee = int(basic_fee.camp_fee) if basic_fee.camp_fee else 0
        transport_fee = int(basic_fee.transport_fee) if basic_fee.transport_fee else 0
        stationary_fee = int(basic_fee.stationary_fee) if basic_fee.stationary_fee else 0
        sports_fee = int(basic_fee.sports_fee ) if basic_fee.sports_fee else 0
        lunch_fee = int(basic_fee.lunch_fee) if basic_fee.lunch_fee else 0
        other_fee = int(basic_fee.other_fee) if basic_fee.other_fee else 0
        late_charge = int(basic_fee.late_charge) if basic_fee.late_charge else 0
        
        logo_path = os.path.join(settings.BASE_DIR, 'static/parentapp/images/lilylogo.png')
        with open(logo_path, 'rb') as image_file:
            encoded = base64.b64encode(image_file.read()).decode('utf-8')
            logo_data = f"data:image/png;base64,{encoded}"

        total = sum([
            admission_fee, caution_fee, tution_fee, function_fee,camp_fee,transport_fee,stationary_fee,lunch_fee,sports_fee,other_fee,late_charge
        ])
        total_in_words = num2words(total)
        student_feedetail = models.StudentFeeDetail.objects.get(student=student,basicfee=basic_fee)
        context = {
            'received_from': received_from,
            'image_path': logo_data,
            'date':datetime.date.today(),
            'parent_name': parent_name,
            'gr_number': gr_number,
            'class_name': class_name,
            'term': term,
            'admission_fee': admission_fee,
            'caution_fee': caution_fee,
            'tution_fee': tution_fee,
            'function_fee': function_fee,
            'camp_fee': camp_fee,
            'transport_fee': transport_fee,
            'stationary_fee': stationary_fee,
            'sports_fee': sports_fee,
            'lunch_fee': lunch_fee,
            'other_fee': other_fee,
            'late_charge': late_charge,
            'total': total,
            'total_in_words': total_in_words,
            'student_feedetail':student_feedetail,
        }
        html = render_to_string("adminapp/oldreciept.html", context)

        pdf_file = BytesIO()
        pisa_status = pisa.CreatePDF(html, dest=pdf_file)
        
        if pisa_status.err:
            return Response({"error": "Error generating PDF"}, status=500)
        
        filename = f"receipts/receipt_{received_from.replace(' ', '_')}_{term.replace(' ', '_')}.pdf"
        path = default_storage.save(filename, ContentFile(pdf_file.getvalue()))

        pdf_url = os.path.join(settings.MEDIA_URL, path)
        return Response({"pdf_url": request.build_absolute_uri(pdf_url)}, status=200)

