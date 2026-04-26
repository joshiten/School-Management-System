from django.shortcuts import render,redirect

from django.views.generic import TemplateView,UpdateView,DeleteView,DetailView,CreateView,ListView

from django.contrib.auth.views import LoginView,LogoutView,PasswordResetView

from django.urls import reverse_lazy

from django.contrib.auth import login,logout

from app_modules.adminapp.forms import CustomAuthenticationForm

from app_modules.adminapp import models

from app_modules.parentapp import forms

import datetime

from django.db.models import Q

from django.http import JsonResponse

from django.contrib import messages

import logging

import calendar

from django.utils.timezone import now

from app_modules.base.mixins import StaffUserRequiredMixin

from django.conf import settings

from django.core.mail import send_mail

# Create your views here.



class ParentLoginView(LoginView):

    template_name = "parentapp/auth/login.html"

    authentication_form = CustomAuthenticationForm

    

    def form_valid(self, form):

        user = form.get_user()

        login(self.request,user)

        messages.success(self.request,f"Welcome {self.request.user}")

        if self.request.user.is_superuser:

            return redirect("adminapp:adminindex")

        elif self.request.user.is_staff:

            return redirect("parentapp:parentindex")

        else:

            return redirect("userapp:userindex")

    

    def form_invalid(self, form):

        response = super().form_invalid(form)

        print(form.errors)

        messages.error(self.request,f"Error, User does not exist")

        return response

    

class ForgotPassowrdView(PasswordResetView):

    template_name = "parentapp/auth/forgotpassword.html"

    success_url = reverse_lazy("parentapp:parentlogin")

    

    def form_valid(self, form):

        email = form.cleaned_data.get('email')

        if email:

            subject = "Password Reset Link"

            message = f"Hello, we received a password reset request for the email address {email}, but the form submission failed."

            from_email = settings.EMAIL_HOST_USER 

            recipient_list = [email]

            send_mail(subject, message, from_email, recipient_list)

            messages.success(self.request,f"Email send successfully")

            

        return super().form_valid(form)



    def form_invalid(self, form):

        response = super().form_invalid(form)

        messages.error(self.request,f"Error, User does not exist")

        return response

    

    

class ParentIndexView(StaffUserRequiredMixin,TemplateView):

    template_name = "parentapp/index.html"

    

class StudentLeaveRequestView(StaffUserRequiredMixin,CreateView):

    model = models.StudentLeaveRequest

    form_class = forms.StudentLeaveRequestForm

    template_name = "parentapp/studentleave.html"

    success_url = reverse_lazy("parentapp:parent_leavelist")

    

    def form_valid(self, form):

        obj = form.save(commit=False)

        obj.user = self.request.user

        student = models.Student.objects.get(user=obj.user)

        obj.student = student

        obj.save()

        messages.success(self.request,f"Student leave request send successfully")

        print("saved")

        return super().form_valid(form)

    

    def form_invalid(self, form):

        response = super().form_invalid(form)

        print(form.errors)

        return response

    

class StudentHolidayView(StaffUserRequiredMixin,TemplateView):

    template_name = "parentapp/holiday.html"

    

    def get_context_data(self, **kwargs):

        context = super().get_context_data(**kwargs)

        current_date = datetime.date.today()

        current_month = current_date.month

        months = [

            (1, 'January'),

            (2, 'February'),

            (3, 'March'),

            (4, 'April'),

            (5, 'May'),

            (6, 'June'),

            (7, 'July'),

            (8, 'August'),

            (9, 'September'),

            (10, 'October'),

            (11, 'November'),

            (12, 'December')

        ]

        selected_month = self.request.GET.get('month', current_month)

        selected_month = int(selected_month)

        if selected_month:

            holidays = models.Holidays.objects.filter(date__month=selected_month)

        else:

            holidays = models.Holidays.objects.filter(date__month=current_month)

            

        context['holidays'] = holidays

        print(f' ==> [Line 64]: \033[38;2;205;194;97m[context]\033[0m({type(context).__name__}) = \033[38;2;141;14;223m{context}\033[0m')

        context['current_date'] = current_date

        context['current_month'] = current_month

        context['selected_month'] = selected_month

        context['months'] = months

        return context

    

class StudentEventView(StaffUserRequiredMixin,TemplateView):

    template_name = "parentapp/event.html"

    

    def get_context_data(self, **kwargs):

        context = super().get_context_data(**kwargs)

        current_date = datetime.date.today()

        context["events"] = models.Events.objects.all()

        context['current_date'] = current_date

        return context

    

class StudentAssignmentView(StaffUserRequiredMixin,TemplateView):

    template_name = "parentapp/assignments.html"

    

    def get_context_data(self, **kwargs):

        context = super().get_context_data(**kwargs)

        user = self.request.user

        current_date = datetime.date.today()

        current_month = current_date.month

        months = [

            (1, 'January'),

            (2, 'February'),

            (3, 'March'),

            (4, 'April'),

            (5, 'May'),

            (6, 'June'),

            (7, 'July'),

            (8, 'August'),

            (9, 'September'),

            (10, 'October'),

            (11, 'November'),

            (12, 'December')

        ]

        selected_month = self.request.GET.get('month', current_month)

        selected_month = int(selected_month)

        selected_year = datetime.datetime.now().year

        print(f' ==> [Line 136]: \033[38;2;28;220;98m[selected_year]\033[0m({type(selected_year).__name__}) = \033[38;2;218;69;99m{selected_year}\033[0m')

        student = models.Student.objects.get(user=user)

        if selected_month:

            context["assignments"] = models.Assignment.objects.filter(standard=student.standard,date__month=selected_month,date__year=selected_year)

        else:

            context["assignments"] = models.Assignment.objects.filter(standard=student.standard,date__month=current_month,date__year=selected_year)

        context['months'] = months

        context['current_date'] = current_date

        context['current_month'] = current_month

        context['selected_month'] = selected_month

        return context

    

class StudentWorksheetView(StaffUserRequiredMixin,TemplateView):

    template_name = "parentapp/worksheet.html"

    

    def get_context_data(self, **kwargs):

        context = super().get_context_data(**kwargs)

        user = self.request.user

        current_date = datetime.date.today()

        current_month = current_date.month

        months = [

            (1, 'January'),

            (2, 'February'),

            (3, 'March'),

            (4, 'April'),

            (5, 'May'),

            (6, 'June'),

            (7, 'July'),

            (8, 'August'),

            (9, 'September'),

            (10, 'October'),

            (11, 'November'),

            (12, 'December')

        ]

        selected_month = self.request.GET.get('month', current_month)

        selected_month = int(selected_month)

        selected_year = datetime.datetime.now().year

        

        student = models.Student.objects.get(user=user)

        if selected_month:

            context["worksheet"] = models.Worksheet.objects.filter(standard=student.standard,date__month=selected_month,date__year=selected_year)

        else:

            context["worksheet"] = models.Worksheet.objects.filter(standard=student.standard,date__month=current_month,date__year=selected_year)

        context['months'] = months

        context['current_date'] = current_date

        context['current_month'] = current_month

        context['selected_month'] = selected_month

        return context

    

class StudentGalleryView(StaffUserRequiredMixin,TemplateView):

    template_name = "parentapp/albums.html"

    

    def get_context_data(self, **kwargs):

        context = super().get_context_data(**kwargs)

        user = self.request.user

        student = models.Student.objects.get(user=user)

        context["gallery"] = models.DailyPhotosDetails.objects.filter(standard=student.standard).order_by('-date')

        print(f' ==> [Line 82]: \033[38;2;188;50;252m[context]\033[0m({type(context).__name__}) = \033[38;2;15;201;177m{context}\033[0m')

        return context  

    

class StudentMealView(StaffUserRequiredMixin,TemplateView):

    template_name = "parentapp/mealplanner.html"

    

    def get_context_data(self, **kwargs):

        context = super().get_context_data(**kwargs)

        current_date = datetime.date.today()

        breakfast = models.BreakFast.objects.filter(date__month=current_date.month)

        lunch = models.Lunch.objects.filter(date__month=current_date.month)

        snacks = models.Snacks.objects.filter(date__month=current_date.month)

        context["meal"] = models.Meal.objects.first()
        
        context["breakfast"] = breakfast

        context["lunch"] = lunch

        context["snacks"] = snacks

        context["current_month"] = current_date

        return context  

    

class StudentLeaveList(StaffUserRequiredMixin,ListView):

    model = models.StudentLeaveRequest

    template_name = "parentapp/leave_list.html"

    context_object_name = "leaves_data"

    

    def get_queryset(self):

        qs = super().get_queryset()

        user = self.request.user

        qs = self.model.objects.filter(user=user)

        return qs

    

class StudentSyllabusView(StaffUserRequiredMixin,TemplateView):

    template_name = "parentapp/syllabus.html"

    

    def get_context_data(self, **kwargs):

        context = super().get_context_data(**kwargs)

        user = self.request.user

        student = models.Student.objects.get(user=user)

        current_date = datetime.datetime.today() 

        current_year = current_date.year  

        next_year = current_year + 1

        syllabi = models.Syllabus.objects.filter(standard=student.standard)  

        

        syllabus_data = {}

        

        for syllabus in syllabi:

            syllabus_inlines = models.SyllabusInline.objects.filter(syllabus=syllabus)

            for inline in syllabus_inlines:

                course = inline.course

                if course not in syllabus_data:

                    syllabus_data[course] = []

                syllabus_data[course].append({

                    'syllabus': syllabus,

                    'inline': inline

                })

        

        context["current_date"] = current_date

        context["next_year"] = next_year

        context["syllabus_data"] = syllabus_data

        return context

    

def newletteradd(request):

    if request.method == "POST":

        form = forms.NewsLetterForm(request.POST)

        if form.is_valid():

            obj = form.save(commit=False)

            obj.save()

            messages.success(request,"Email Added to Daily Newsletter")

        else:

            messages.error(request,"Error, Try After Sometime")

            print(form.errors)

    return redirect(request.META.get('HTTP_REFERER', '/'))

    

class StudentFeeDetailView(StaffUserRequiredMixin,TemplateView):

    template_name = "parentapp/fee_detail.html"

    

    def get_context_data(self, **kwargs):

        context = super().get_context_data(**kwargs)

        user = self.request.user

        current_year = datetime.datetime.today().year

        next_year = current_year + 1

        

        student = models.Student.objects.get(user=user)

        context["student"] = student

        context["current_year"] = current_year

        context["next_year"] = next_year

        basic_fees = models.BasicFee.objects.filter(standard=student.standard,for_new_student=student.is_new_student)

        context["basic_fee"] = basic_fees

        

        student_fee_details = models.StudentFeeDetail.objects.filter(student=student)

        context["student_fee_details"] = student_fee_details



        total_fee = 0

        for fee in basic_fees:

            total_fee += fee.admission_fee or 0

            total_fee += fee.caution_fee or 0

            total_fee += fee.stationary_fee or 0

            total_fee += fee.tution_fee or 0

            total_fee += fee.function_fee or 0
            total_fee += fee.camp_fee or 0
            total_fee += fee.sports_fee or 0
            total_fee += fee.transport_fee or 0
            total_fee += fee.lunch_fee or 0
            total_fee += fee.other_fee or 0

        context["total_fee"] = total_fee

        print(f' ==> [Line 303]: \033[38;2;160;107;252m[context]\033[0m({type(context).__name__}) = \033[38;2;111;95;236m{context}\033[0m')

        return context

    

class StudentFeedbackListView(StaffUserRequiredMixin,ListView):

    model = models.Feedback

    template_name = "parentapp/feedback.html"

    context_object_name = "feedback_data"

    

    def get_queryset(self):

        qs = super().get_queryset()

        user = self.request.user

        qs = self.model.objects.filter(user=user)

        return qs

    

class StudentFeedbackCreateView(StaffUserRequiredMixin,CreateView):

    model = models.Feedback

    form_class = forms.StudentFeedbackForm

    template_name = "parentapp/feedback.html"

    success_url = reverse_lazy("parentapp:parent_studentfeedback")



    def form_valid(self, form):

        obj = form.save(commit=False)

        obj.user = self.request.user

        obj.save()

        messages.success(self.request,'Feedback Sent Successfully')

        return super().form_valid(form)

    

    def form_invalid(self, form):

        response = super().form_invalid(form)

        print(form.errors)

        messages.error(self.request,'Error, Try After Sometime')

        return response

    

class StudentTimeTableView(StaffUserRequiredMixin,ListView):

    model = models.TimeTable

    template_name = "parentapp/timetable.html"

    # context_object_name = "timetable_data"



    # def get_queryset(self):

    #     user = self.request.user 

    #     student = models.Student.objects.get(user=user)

    #     # standard_id = self.kwargs.get('standard_id')  

    #     if student.standard:

    #         qs1 = models.TimeTable.objects.filter(standard_id=student.standard).prefetch_related('timetables__course').order_by('date')

    #         print(f' ==> [Line 311]: \033[38;2;194;152;3m[qs1]\033[0m({type(qs1).__name__}) = \033[38;2;226;179;42m{qs1}\033[0m')

    #         return qs1

    #     qs = models.TimeTable.objects.prefetch_related('timetables')

    #     print(f' ==> [Line 313]: \033[38;2;65;38;63m[qs]\033[0m({type(qs).__name__}) = \033[38;2;192;64;13m{qs}\033[0m')

    #     return qs



    def get_context_data(self, **kwargs):

        context = super().get_context_data(**kwargs)

        # timetable_data = []

        # for timetable in context['timetable_data']:

        #     day_data = {

        #         'date': timetable.date,

        #         'sessions': []  

        #     }

            

        #     for timetable_inline in timetable.timetables.all():

        #         session = {

        #             'session':timetable_inline.session,
        #             'start_time': timetable_inline.start_time.strftime("%H:%M"),

        #             'end_time': timetable_inline.end_time.strftime("%H:%M"),

        #             'course_name': timetable_inline.course.name,  
        #             'description': timetable_inline.indescription,  

        #         }

        #         day_data['sessions'].append(session)

            

        #     timetable_data.append(day_data)

        

        # max_sessions = max(len(day['sessions']) for day in timetable_data) if timetable_data else 0

        

        # context['max_sessions'] = max_sessions
        user = self.request.user
        try:
            student = models.Student.objects.get(user=user)
        except:
            student = None
        context['timetable_data'] = models.WeeklyTimeTable.objects.filter(standard=student.standard).last()
        print(f' ==> [Line 399]: \033[38;2;28;219;123m[context]\033[0m({type(context).__name__}) = \033[38;2;130;135;40m{context}\033[0m')
        return context



class StudentProfileView(StaffUserRequiredMixin,TemplateView):

    template_name = "parentapp/parent_profile.html"

    

    def get_context_data(self, **kwargs):

        context = super().get_context_data(**kwargs)

        context["student"] = models.Student.objects.get(user=self.request.user) 

        return context

    

logger = logging.getLogger(__name__)



from django.utils import timezone 



class StudentAttendanceView(StaffUserRequiredMixin,TemplateView):

    template_name = "parentapp/attendance.html"

    

    def get_attendance_data(self, month, year):

        user = self.request.user 

        student = models.Student.objects.get(user=user)

        print(f' ==> [Line 408]: \033[38;2;183;130;7m[student]\033[0m({type(student).__name__}) = \033[38;2;230;136;146m{student}\033[0m')

        first_day_of_month = timezone.datetime(year, month, 1)

        last_day_of_month = timezone.datetime(year, month, calendar.monthrange(year, month)[1])



        attendance_records = models.StudentAttendance.objects.filter(

            student=student,

            date__range=[first_day_of_month, last_day_of_month]

        )



        attendance_data = {}

        for record in attendance_records:

            day_of_month = record.date.day

            attendance_data[day_of_month] = {

                'status': record.status,

                'remark': record.remark or '',

            }

        

        print(f' ==> [Line 553]: \033[38;2;214;194;233m[attendance_data]\033[0m({type(attendance_data).__name__}) = \033[38;2;9;82;148m{attendance_data}\033[0m')

        return attendance_data



    def get(self, request, *args, **kwargs):

        if request.headers.get('X-Requested-With') == 'XMLHttpRequest':

            month = int(request.GET.get('month'))

            year = int(request.GET.get('year'))



            attendance_data = self.get_attendance_data(month, year)

            print(f' ==> [Line 569]: \033[38;2;229;151;1m[attendance_data]\033[0m({type(attendance_data).__name__}) = \033[38;2;121;155;196m{attendance_data}\033[0m')

            num_days_in_month = calendar.monthrange(year, month)[1]

            print(f' ==> [Line 571]: \033[38;2;51;198;52m[num_days_in_month]\033[0m({type(num_days_in_month).__name__}) = \033[38;2;205;94;100m{num_days_in_month}\033[0m')

            current_month = calendar.month_name[month]

            print(f' ==> [Line 573]: \033[38;2;229;82;139m[current_month]\033[0m({type(current_month).__name__}) = \033[38;2;95;222;151m{current_month}\033[0m')

            

            return JsonResponse({

                'attendance_data': attendance_data,

                'num_days_in_month': num_days_in_month,

                'current_month': current_month,

                'current_year': year,

            })

        return super().get(request, *args, **kwargs)

    

class ParentMessageListView(StaffUserRequiredMixin,ListView):

    model = models.Messages

    template_name = "parentapp/message.html"

    context_object_name = "messages_data"

    

    def get_queryset(self):

        qs =  super().get_queryset()

        user = self.request.user

        qs = self.model.objects.filter(Q(from_user=user) | Q(to_user=user)).order_by('created_at')

        print(f' ==> [Line 461]: \033[38;2;54;22;111m[qs]\033[0m({type(qs).__name__}) = \033[38;2;70;50;145m{qs}\033[0m')

        return qs 

    

    def get_context_data(self, **kwargs):

        context = super().get_context_data(**kwargs)

        context["admin_user"] = models.User.objects.filter(is_superuser=True).first() 

        context["standard"] = models.Standard.objects.all()

        return context

    

    def post(self,*args,**kwargs):

        message = self.request.POST.get('message')

        to_user = self.request.POST.get('to_user')

        to_data = models.User.objects.get(username=to_user)

        msg = models.Messages.objects.create(from_user=self.request.user,to_user=to_data,message=message)

        print(f' ==> [Line 480]: \033[38;2;247;206;157m[msg]\033[0m({type(msg).__name__}) = \033[38;2;100;99;128m{msg}\033[0m')

        messages.success(self.request,'Message Sent Successfully')

        return redirect("parentapp:parent_messages")

   

   