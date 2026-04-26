from django.shortcuts import get_object_or_404, render,redirect,HttpResponse

from django.views.generic import TemplateView,UpdateView,ListView,DeleteView,DetailView,View,CreateView

from django.contrib.auth.views import LoginView,LogoutView,PasswordResetView

from django.contrib.auth import update_session_auth_hash,login

from django.urls import reverse_lazy

from app_modules.adminapp import models

from app_modules.adminapp import forms

from django.conf import settings

from django.core.mail import send_mail

import datetime

from django.contrib import messages

from django_datatables_too.mixins import DataTableMixin

from django.db.models import Q

from django.http import JsonResponse,HttpResponseBadRequest

from app_modules.base.mixins import SuperUserRequiredMixin

from django.core.paginator import Paginator

from django.utils.dateparse import parse_date

from num2words import num2words

import os
# Create your views here.





class UserIndexView(SuperUserRequiredMixin,TemplateView):

    template_name = "adminapp/index.html"

    

    def get_context_data(self, **kwargs):

        context = super().get_context_data(**kwargs)

        current_year = datetime.datetime.now().year

        years = [current_year - i for i in range(9, -1, -1)]

        student_data = []

        enquiry_data = []

        

        for year in years:

            student_count = models.Student.objects.filter(register_date__year=year).count()

            enquiry_count = models.AdmissionEnquiry.objects.filter(date__year=year).count()

            student_data.append(student_count)

            enquiry_data.append(enquiry_count)

            

        context["years"] = years

        context["student_data"] = student_data

        context["enquiry_data"] = enquiry_data

        context["student_count"] = models.Student.objects.all().count()

        context["staff_count"] = models.Staff.objects.filter(is_registered=True).count()

        context["feedback_count"] = models.Feedback.objects.all().count()

        context["user_visits"] = models.UserVisit.objects.all().count()

        return context

    

class AdminLoginView(LoginView):

    template_name = "adminapp/auth/login.html"

    authentication_form = forms.CustomAuthenticationForm

    success_url = reverse_lazy("adminapp:adminindex")

    

    def form_valid(self, form):

        messages.success(self.request,"Login Successfull")

        return super().form_valid(form)

    

    def form_invalid(self, form):

        response = super().form_invalid(form)

        messages.error(self.request,"Error, Try After Sometime")

        return response

    

class AdminLogoutView(LogoutView):

    template_name = "adminapp/auth/login.html"

    

    def dispatch(self, request, *args, **kwargs):

        messages.success(request, "Logged Out Successfully")

        return super().dispatch(request, *args, **kwargs)



    

class AdminRegisterView(CreateView):

    model = models.User

    form_class = forms.UserForm

    template_name = "adminapp/auth/register.html"

    success_url = reverse_lazy("adminapp:adminlogin")

    

    def form_valid(self, form):

        form

        messages.success(self.request,"User Registered Successfully")

        return super().form_valid(form)

    

    def form_invalid(self, form):

        response = super().form_invalid(form)

        messages.error(self.request,"Error, Try After Sometime")

        return response

    

class AdminForgotPassword(PasswordResetView):

    template_name = "adminapp/auth/forgot_password.html"

    success_url = reverse_lazy("adminapp:adminlogin")

    

    def form_valid(self, form):

        email = form.cleaned_data.get('email')

        if email:

            subject = "Password Reset Link"

            message = f"Hello, we received a password reset request for the email address {email}, but the form submission failed."

            from_email = settings.EMAIL_HOST_USER 

            recipient_list = [email]

            send_mail(subject, message, from_email, recipient_list)

            messages.success(self.request,"Email Sent Successfully")

            

        return super().form_valid(form)

    

    def form_invalid(self, form):

        response = super().form_invalid(form)

        messages.error(self.request,"Error, Try After Sometime")

        return response

    

class AdminResetPassword(SuperUserRequiredMixin,TemplateView):

    template_name = "adminapp/auth/reset_password.html"

    

    def post(self, request, *args, **kwargs):

        form = forms.ResetPasswordForm(request.POST)

        if form.is_valid():

            email = form.cleaned_data['email']

            password = form.cleaned_data['password']

            confirm_password = form.cleaned_data['confirm_password']

            

            if password != confirm_password:

                messages.error(self.request,"Error, Password Does not Match")

                return render(request, self.template_name, {'form': form})  



            try:

                user = models.User.objects.get(username=email)

            except models.User.DoesNotExist:

                messages.error(self.request,"Error, User does not Exist")

                return render(request, self.template_name, {'form': form})



            user.set_password(password)

            user.save()



            update_session_auth_hash(request, user)

            login(request,user)

            messages.success(self.request,"Password Changed Successfully")

            

            return redirect("adminapp:adminindex")  

        else:

            print(form.errors)

            messages.error(self.request,"Error, Try After Sometime")

            return redirect("adminapp:adminreset")  

     

# ----------------------------------------------------------------- MEAL CRUD ----------------------------------------------------------------------------------



class MealCreateView(SuperUserRequiredMixin,CreateView):

    model = models.Meal

    form_class = forms.MealForm

    template_name = "adminapp/meal_add.html"

    success_url = reverse_lazy("adminapp:meal_list")

    

    def form_valid(self, form):

        form

        messages.success(self.request,"Meal Added Successfully")

        return super().form_valid(form)

    

    def form_invalid(self, form):

        response = super().form_invalid(form)

        messages.error(self.request,"Error, Try After Sometime")

        return response

    

class MealListView(SuperUserRequiredMixin,ListView):

    model = models.Meal

    template_name = "adminapp/meal_list.html"

    context_object_name = "meal_data"

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["meal"] = models.Meal.objects.first()
        return context
    

    def get_queryset(self):

        qs = super().get_queryset()

        qs = self.model.objects.order_by('-id')

        return qs

    

class MealUpdateView(SuperUserRequiredMixin,UpdateView):

    model = models.Meal

    form_class = forms.MealForm

    template_name = "adminapp/meal_update.html"

    success_url = reverse_lazy("adminapp:meal_list")

    

    def form_valid(self, form):

        form

        messages.success(self.request,"Meal Updated Successfully")

        return super().form_valid(form)

    

    def form_invalid(self, form):

        response = super().form_invalid(form)

        messages.error(self.request,"Error, Try After Sometime")

        return response

    

class MealDeleteView(SuperUserRequiredMixin,DeleteView):

    model = models.Meal

    template_name = "adminapp/meal_list.html"

    success_url = reverse_lazy("adminapp:meal_list")

    

    def form_valid(self, form):

        form

        messages.success(self.request,"Meal Deleted Successfully")

        return super().form_valid(form)

    

    def form_invalid(self, form):

        response = super().form_invalid(form)

        messages.error(self.request,"Error, Try After Sometime")

        return response

    

# class MealDataTableAjaxView(SuperUserRequiredMixin,DataTableMixin,View):

#     model = models.Meal

#     queryset = models.Meal.objects.all().order_by('-id')

    

#     def _get_actions(self, obj):

#         """Get action buttons w/links."""

#         return f'<a href="{obj.get_update_url()}" title="Edit" class="btn btn-primary btn-xs"><i class="fa fa-edit"></i></a> <a data-title="{obj}" title="Delete" onclick="showDeletemodal({obj.id})" data-bs-toggle="modal" class="btn btn-danger btn-xs btn-delete"><i class="fa fa-trash" style="color:white";></i></a>'

#     def filter_queryset(self, qs):

#         """Return the list of items for this view."""

#         start_date = self.request.GET.get('start_date')

#         end_date = self.request.GET.get('end_date')

#         if self.search:

#             return qs.filter(

#                 #  Q(state__icontains=self.search) |

#                 Q(name__icontains=self.search) |

#                 Q(description__icontains=self.search) 

#             )

#         if start_date and end_date:

#             start_date = parse_date(start_date)

#             end_date = parse_date(end_date)

#             qs = qs.filter(created_at__gte=start_date, created_at__lte=end_date)

#             return qs

#         return qs

#     def prepare_results(self, qs,start_index):

#         data = []

#         for index,o in enumerate(qs):

#             global_index = start_index + index + 1

#             data.append({

#                 'id': global_index,

#                 'name': o.name if o.name else '',

#                 'date': o.date.date() if o.date else '',

#                 'description': o.description if o.description else '',

#                 'actions': self._get_actions(o)

#             })

#         return data

#     def get(self, request, *args, **kwargs):

#         start = int(request.GET.get('start', 0))  

#         length = int(request.GET.get('length', 10))

#         queryset = self.filter_queryset(self.queryset)

#         paginator = Paginator(queryset, length)

#         page_number = (start // length) + 1  

#         paginated_queryset = paginator.get_page(page_number)

#         data = self.prepare_results(paginated_queryset,start)

#         response_data = {

#             'draw': int(request.GET.get('draw', 0)),  

#             'recordsTotal': queryset.count(),  

#             'recordsFiltered': paginator.count,

#             'data': data  

#         }

#         return JsonResponse(response_data)

           

# ----------------------------------------------------------------- BREAKFAST CRUD ----------------------------------------------------------------------------------



class BreakFastCreateView(SuperUserRequiredMixin,CreateView):

    model = models.BreakFast

    form_class = forms.BreakFastForm

    template_name = "adminapp/breakfast_add.html"

    success_url = reverse_lazy("adminapp:breakfast_list")

    

    def form_valid(self, form):

        form

        messages.success(self.request,"Breakfast Added Successfully")

        return super().form_valid(form)

    

    def form_invalid(self, form):

        response = super().form_invalid(form)

        messages.error(self.request,"Error, Try After Sometime")

        return response

    

class BreakFastListView(SuperUserRequiredMixin,ListView):

    model = models.BreakFast

    template_name = "adminapp/breakfast_list.html"

    context_object_name = "breakfast_data"

    

    def get_queryset(self):

        qs = super().get_queryset()

        qs = self.model.objects.order_by('-id')

        return qs

    

class BreakFastUpdateView(SuperUserRequiredMixin,UpdateView):

    model = models.BreakFast

    form_class = forms.BreakFastForm

    template_name = "adminapp/breakfast_update.html"

    success_url = reverse_lazy("adminapp:breakfast_list")

    

    def form_valid(self, form):

        form

        messages.success(self.request,"Breakfast Updated Successfully")

        return super().form_valid(form)

    

    def form_invalid(self, form):

        response = super().form_invalid(form)

        messages.error(self.request,"Error, Try After Sometime")

        return response

    

class BreakFastDeleteView(SuperUserRequiredMixin,DeleteView):

    model = models.BreakFast

    template_name = "adminapp/breakfast_list.html"

    success_url = reverse_lazy("adminapp:breakfast_list")

    

    def form_valid(self, form):

        form

        messages.success(self.request,"Breakfast Deleted Successfully")

        return super().form_valid(form)

    

    def form_invalid(self, form):

        response = super().form_invalid(form)

        messages.error(self.request,"Error, Try After Sometime")

        return response

    

class BreakFastDataTableAjaxView(SuperUserRequiredMixin,DataTableMixin,View):

    model = models.BreakFast

    queryset = models.BreakFast.objects.all().order_by('-id')

    

    def _get_actions(self, obj):

        """Get action buttons w/links."""

        return f'<a href="{obj.get_update_url()}" title="Edit" class="btn btn-primary btn-xs"><i class="fa fa-edit"></i></a> <a data-title="{obj}" title="Delete" onclick="showDeletemodal({obj.id})" data-bs-toggle="modal" class="btn btn-danger btn-xs btn-delete"><i class="fa fa-trash" style="color:white";></i></a>'

    def filter_queryset(self, qs):

        """Return the list of items for this view."""

        start_date = self.request.GET.get('start_date')

        end_date = self.request.GET.get('end_date')

        if self.search:

            return qs.filter(

                #  Q(state__icontains=self.search) |

                Q(name__icontains=self.search) |

                Q(description__icontains=self.search) 

            )

        if start_date and end_date:

            start_date = parse_date(start_date)

            end_date = parse_date(end_date)

            qs = qs.filter(created_at__gte=start_date, created_at__lte=end_date)

            return qs

        return qs

    def prepare_results(self, qs,start_index):

        data = []

        for index,o in enumerate(qs):

            global_index = start_index + index + 1

            data.append({

                'id': global_index,

                'name': o.name if o.name else '',

                'date': o.date.date() if o.date else '',

                'description': o.description if o.description else '',

                'actions': self._get_actions(o)

            })

        return data

    def get(self, request, *args, **kwargs):

        start = int(request.GET.get('start', 0))  

        length = int(request.GET.get('length', 10))

        queryset = self.filter_queryset(self.queryset)

        paginator = Paginator(queryset, length)

        page_number = (start // length) + 1  

        paginated_queryset = paginator.get_page(page_number)

        data = self.prepare_results(paginated_queryset,start)

        response_data = {

            'draw': int(request.GET.get('draw', 0)),  

            'recordsTotal': queryset.count(),  

            'recordsFiltered': paginator.count,

            'data': data  

        }

        return JsonResponse(response_data)

    

# ----------------------------------------------------------------- SNACKS CRUD ----------------------------------------------------------------------------------



class SnackCreateView(SuperUserRequiredMixin,CreateView):

    model = models.Snacks

    form_class = forms.SnacksForm

    template_name = "adminapp/snacks_add.html"

    success_url = reverse_lazy("adminapp:snacks_list")

    

    def form_valid(self, form):

        form

        messages.success(self.request,"Snacks Added Successfully")

        return super().form_valid(form)

    

    def form_invalid(self, form):

        response = super().form_invalid(form)

        messages.error(self.request,"Error, Try After Sometime")

        return response

    

class SnackListView(SuperUserRequiredMixin,ListView):

    model = models.Snacks

    template_name = "adminapp/snacks_list.html"

    context_object_name = "snacks_data"

    

    def get_queryset(self):

        qs = super().get_queryset()

        qs = self.model.objects.order_by('-id')

        return qs

    

class SnackUpdateView(SuperUserRequiredMixin,UpdateView):

    model = models.Snacks

    form_class = forms.SnacksForm

    template_name = "adminapp/snacks_update.html"

    success_url = reverse_lazy("adminapp:snacks_list")

    

    def form_valid(self, form):

        form

        messages.success(self.request,"Snacks Updated Successfully")

        return super().form_valid(form)

    

    def form_invalid(self, form):

        response = super().form_invalid(form)

        messages.error(self.request,"Error, Try After Sometime")

        return response

    

class SnackDeleteView(SuperUserRequiredMixin,DeleteView):

    model = models.Snacks

    template_name = "adminapp/snacks_list.html"

    success_url = reverse_lazy("adminapp:snacks_list")

    

    def form_valid(self, form):

        form

        messages.success(self.request,"Snacks Deleted Successfully")

        return super().form_valid(form)

    

    def form_invalid(self, form):

        response = super().form_invalid(form)

        messages.error(self.request,"Error, Try After Sometime")

        return response

    

class SnacksDataTableAjaxView(SuperUserRequiredMixin,DataTableMixin,View):

    model = models.Snacks

    queryset = models.Snacks.objects.all().order_by('-id')

    

    def _get_actions(self, obj):

        """Get action buttons w/links."""

        return f'<a href="{obj.get_update_url()}" title="Edit" class="btn btn-primary btn-xs"><i class="fa fa-edit"></i></a> <a data-title="{obj}" title="Delete" onclick="showDeletemodal({obj.id})" data-bs-toggle="modal" class="btn btn-danger btn-xs btn-delete"><i class="fa fa-trash" style="color:white";></i></a>'

    def filter_queryset(self, qs):

        """Return the list of items for this view."""

        start_date = self.request.GET.get('start_date')

        end_date = self.request.GET.get('end_date')

        if self.search:

            return qs.filter(

                #  Q(state__icontains=self.search) |

                Q(name__icontains=self.search) |

                Q(description__icontains=self.search) 

            )

        if start_date and end_date:

            start_date = parse_date(start_date)

            end_date = parse_date(end_date)

            qs = qs.filter(created_at__gte=start_date, created_at__lte=end_date)

            return qs

        return qs

    def prepare_results(self, qs,start_index):

        data = []

        for index,o in enumerate(qs):

            global_index = start_index + index + 1

            data.append({

                'id': global_index,

                'name': o.name if o.name else '',

                'date': o.date.date() if o.date else '',

                'description': o.description if o.description else '',

                'actions': self._get_actions(o)

            })

        return data

    def get(self, request, *args, **kwargs):

        start = int(request.GET.get('start', 0))  

        length = int(request.GET.get('length', 10))

        queryset = self.filter_queryset(self.queryset)

        paginator = Paginator(queryset, length)

        page_number = (start // length) + 1  

        paginated_queryset = paginator.get_page(page_number)

        data = self.prepare_results(paginated_queryset,start)

        response_data = {

            'draw': int(request.GET.get('draw', 0)),  

            'recordsTotal': queryset.count(),  

            'recordsFiltered': paginator.count,

            'data': data  

        }

        return JsonResponse(response_data)

    

# ----------------------------------------------------------------- LUNCH CRUD ----------------------------------------------------------------------------------



class LunchCreateView(SuperUserRequiredMixin,CreateView):

    model = models.Lunch

    form_class = forms.LunchForm

    template_name = "adminapp/lunch_add.html"

    success_url = reverse_lazy("adminapp:lunch_list")

    

    def form_valid(self, form):

        obj = form.save()

        inname = self.request.POST.getlist('inlinename')

        inremark = self.request.POST.getlist('inlineremark')

        for inname,inremark in zip(inname,inremark):

            inline = models.LunchInline.objects.create(lunch=obj,name=inname,description=inremark)

            

        messages.success(self.request,"Lunch Added Successfully")

        return super().form_valid(form)

    

    def form_invalid(self, form):

        response = super().form_invalid(form)

        messages.error(self.request,"Error, Try After Sometime")

        return response

    

class LunchListView(SuperUserRequiredMixin,ListView):

    model = models.Lunch

    template_name = "adminapp/lunch_list.html"

    context_object_name = "lunch_data"

    

    def get_queryset(self):

        qs = super().get_queryset()

        qs = self.model.objects.order_by('-id')

        return qs

    

class LunchUpdateView(SuperUserRequiredMixin,UpdateView):

    model = models.Lunch

    form_class = forms.LunchForm

    template_name = "adminapp/lunch_update.html"

    success_url = reverse_lazy("adminapp:lunch_list")

    

    def get_context_data(self, **kwargs):

        context = super().get_context_data(**kwargs)

        context["inline"] = models.LunchInline.objects.filter(lunch=self.get_object())

        return context

    

    def form_valid(self, form):

        obj = form.save()

        inname = self.request.POST.getlist('inlinename')

        inremark = self.request.POST.getlist('inlineremark')

        models.LunchInline.objects.filter(lunch=obj).delete()

        for inname,inremark in zip(inname,inremark):

            inline = models.LunchInline.objects.create(lunch=obj,name=inname,description=inremark)

        

        messages.success(self.request,"Lunch Updated Successfully")

        return super().form_valid(form)

    

    def form_invalid(self, form):

        response = super().form_invalid(form)

        messages.error(self.request,"Error, Try After Sometime")

        return response

    

class LunchDeleteView(SuperUserRequiredMixin,DeleteView):

    model = models.Lunch

    template_name = "adminapp/lunch_list.html"

    success_url = reverse_lazy("adminapp:lunch_list")

    

    def form_valid(self, form):

        form

        messages.success(self.request,"Lunch Deleted Successfully")

        return super().form_valid(form)

    

    def form_invalid(self, form):

        response = super().form_invalid(form)

        messages.error(self.request,"Error, Try After Sometime")

        return response

    

class LunchDataTableAjaxView(SuperUserRequiredMixin,DataTableMixin,View):

    model = models.Lunch

    queryset = models.Lunch.objects.all().order_by('-id')

    

    def _get_actions(self, obj):

        """Get action buttons w/links."""

        return f'<a href="{obj.get_update_url()}" title="Edit" class="btn btn-primary btn-xs"><i class="fa fa-edit"></i></a> <a data-title="{obj}" title="Delete" onclick="showDeletemodal({obj.id})" data-bs-toggle="modal" class="btn btn-danger btn-xs btn-delete"><i class="fa fa-trash" style="color:white";></i></a>'

    def filter_queryset(self, qs):

        """Return the list of items for this view."""

        start_date = self.request.GET.get('start_date')

        end_date = self.request.GET.get('end_date')

        if self.search:

            return qs.filter(

                #  Q(state__icontains=self.search) |

                Q(name__icontains=self.search) |

                Q(description__icontains=self.search) 

            )

        if start_date and end_date:

            start_date = parse_date(start_date)

            end_date = parse_date(end_date)

            qs = qs.filter(created_at__gte=start_date, created_at__lte=end_date)

            return qs

        return qs

    def prepare_results(self, qs,start_index):

        data = []

        for index,o in enumerate(qs):

            global_index = start_index + index + 1

            inline_data = o.lunch_menu.all()

            inline_details = " ".join([f"<li>{item.name} - {item.description} </li><br>" for item in inline_data])

            

            data.append({

                'id': global_index,

                'name': o.name,

                'date': o.date.date() if o.date else '',

                'menu': inline_details,

                'description': o.description,

                'actions': self._get_actions(o)

            })

        return data

    def get(self, request, *args, **kwargs):

        start = int(request.GET.get('start', 0))  

        length = int(request.GET.get('length', 10))

        queryset = self.filter_queryset(self.queryset)

        paginator = Paginator(queryset, length)

        page_number = (start // length) + 1  

        paginated_queryset = paginator.get_page(page_number)

        data = self.prepare_results(paginated_queryset,start)

        response_data = {

            'draw': int(request.GET.get('draw', 0)),  

            'recordsTotal': queryset.count(),  

            'recordsFiltered': paginator.count,

            'data': data  

        }

        return JsonResponse(response_data)

    

# ----------------------------------------------------------------- COURSE CRUD ----------------------------------------------------------------------------------



class CourseCreateView(SuperUserRequiredMixin,CreateView):

    model = models.Course

    form_class = forms.CourseForm

    template_name = "adminapp/course_add.html"

    success_url = reverse_lazy("adminapp:course_list")

    

    def form_valid(self, form):

        form

        messages.success(self.request,"Course Added Successfully")

        return super().form_valid(form)

    

    def form_invalid(self, form):

        response = super().form_invalid(form)

        messages.error(self.request,"Error, Try After Sometime")

        return response

    

class CourseListView(SuperUserRequiredMixin,ListView):

    model = models.Course

    template_name = "adminapp/course_list.html"

    context_object_name = "course_data"

    

    def get_queryset(self):

        qs = super().get_queryset()

        qs = self.model.objects.order_by('-id')

        return qs

    

class CourseUpdateView(SuperUserRequiredMixin,UpdateView):

    model = models.Course

    form_class = forms.CourseForm

    template_name = "adminapp/course_update.html"

    success_url = reverse_lazy("adminapp:course_list")

    

    def form_valid(self, form):

        form

        messages.success(self.request,"Course Updated Successfully")

        return super().form_valid(form)

    

    def form_invalid(self, form):

        response = super().form_invalid(form)

        messages.error(self.request,"Error, Try After Sometime")

        return response

    

class CourseDeleteView(SuperUserRequiredMixin,DeleteView):

    model = models.Course

    template_name = "adminapp/course_list.html"

    success_url = reverse_lazy("adminapp:course_list")



    def form_valid(self, form):

        form

        messages.success(self.request,"Course Deleted Successfully")

        return super().form_valid(form)



    def form_invalid(self, form):

        response = super().form_invalid(form)

        messages.error(self.request,"Error, Try After Sometime")

        return response

    

class CourseDataTableAjaxView(SuperUserRequiredMixin,DataTableMixin,View):

    model = models.Course

    queryset = models.Course.objects.all().order_by('-id')

    

    def _get_actions(self, obj):

        """Get action buttons w/links."""

        return f'<a href="{obj.get_update_url()}" title="Edit" class="btn btn-primary btn-xs"><i class="fa fa-edit"></i></a> <a data-title="{obj}" title="Delete" onclick="showDeletemodal({obj.id})" data-bs-toggle="modal" class="btn btn-danger btn-xs btn-delete"><i class="fa fa-trash" style="color:white";></i></a>'

    def filter_queryset(self, qs):

        """Return the list of items for this view."""

        start_date = self.request.GET.get('start_date')

        end_date = self.request.GET.get('end_date')

        if self.search:

            return qs.filter(

                #  Q(state__icontains=self.search) |

                Q(name__icontains=self.search) 

            )

        if start_date and end_date:

            start_date = parse_date(start_date)

            end_date = parse_date(end_date)

            qs = qs.filter(created_at__gte=start_date, created_at__lte=end_date)

            return qs

        return qs

    def prepare_results(self, qs,start_index):

        data = []

        for index,o in enumerate(qs):

            global_index = start_index + index + 1

            data.append({

                'id': global_index,

                'name': o.name,

                'actions': self._get_actions(o)

            })

        return data

    def get(self, request, *args, **kwargs):

        start = int(request.GET.get('start', 0))  

        length = int(request.GET.get('length', 10))

        queryset = self.filter_queryset(self.queryset)

        paginator = Paginator(queryset, length)

        page_number = (start // length) + 1  

        paginated_queryset = paginator.get_page(page_number)

        data = self.prepare_results(paginated_queryset,start)

        response_data = {

            'draw': int(request.GET.get('draw', 0)),  

            'recordsTotal': queryset.count(),  

            'recordsFiltered': paginator.count,

            'data': data  

        }

        return JsonResponse(response_data)

    

# ----------------------------------------------------------------- STANDARD CRUD ----------------------------------------------------------------------------------



class StandardCreateView(SuperUserRequiredMixin,CreateView):

    model = models.Standard

    form_class = forms.StandardForm

    template_name = "adminapp/standard_add.html"

    success_url = reverse_lazy("adminapp:standard_list")

    

    def form_valid(self, form):

        form

        messages.success(self.request,"Standard Added Successfully")

        return super().form_valid(form)

    

    def form_invalid(self, form):

        response = super().form_invalid(form)

        messages.error(self.request,"Error, Try After Sometime")

        return response

    

class StandardListView(SuperUserRequiredMixin,ListView):

    model = models.Standard

    template_name = "adminapp/standard_list.html"

    context_object_name = "standard_data"

    

    def get_queryset(self):

        qs = super().get_queryset()

        qs = self.model.objects.order_by('-id')

        return qs

    

class StandardUpdateView(SuperUserRequiredMixin,UpdateView):

    model = models.Standard

    form_class = forms.StandardForm

    template_name = "adminapp/standard_update.html"

    success_url = reverse_lazy("adminapp:standard_list")

    

    def form_valid(self, form):

        form

        messages.success(self.request,"Standard Updated Successfully")

        return super().form_valid(form)

    

    def form_invalid(self, form):

        response = super().form_invalid(form)

        messages.error(self.request,"Error, Try After Sometime")

        return response

    

class StandardDeleteView(SuperUserRequiredMixin,DeleteView):

    model = models.Standard

    template_name = "adminapp/standard_list.html"

    success_url = reverse_lazy("adminapp:standard_list")

    

    def form_valid(self, form):

        form

        messages.success(self.request,"Course Deleted Successfully")

        return super().form_valid(form)

    

    def form_invalid(self, form):

        response = super().form_invalid(form)

        messages.error(self.request,"Error, Try After Sometime")

        return response

    

class StandardDataTableAjaxView(SuperUserRequiredMixin,DataTableMixin,View):

    model = models.Standard

    queryset = models.Standard.objects.all().order_by('-id')

    

    def _get_actions(self, obj):

        """Get action buttons w/links."""

        return f'<a href="{obj.get_update_url()}" title="Edit" class="btn btn-primary btn-xs"><i class="fa fa-edit"></i></a> <a data-title="{obj}" title="Delete" onclick="showDeletemodal({obj.id})" data-bs-toggle="modal" class="btn btn-danger btn-xs btn-delete"><i class="fa fa-trash" style="color:white";></i></a>'

    def filter_queryset(self, qs):

        """Return the list of items for this view."""

        start_date = self.request.GET.get('start_date')

        end_date = self.request.GET.get('end_date')

        if self.search:

            return qs.filter(

                #  Q(state__icontains=self.search) |

                Q(name__icontains=self.search) 

            )

        if start_date and end_date:

            start_date = parse_date(start_date)

            end_date = parse_date(end_date)

            qs = qs.filter(created_at__gte=start_date, created_at__lte=end_date)

            return qs

        return qs

    def prepare_results(self, qs,start_index):

        data = []

        for index,o in enumerate(qs):

            global_index = start_index + index + 1

            data.append({

                'id': global_index,

                'name': o.name,

                'actions': self._get_actions(o)

            })

        return data

    def get(self, request, *args, **kwargs):

        start = int(request.GET.get('start', 0))  

        length = int(request.GET.get('length', 10))

        queryset = self.filter_queryset(self.queryset)

        paginator = Paginator(queryset, length)

        page_number = (start // length) + 1  

        paginated_queryset = paginator.get_page(page_number)

        data = self.prepare_results(paginated_queryset,start)

        response_data = {

            'draw': int(request.GET.get('draw', 0)),  

            'recordsTotal': queryset.count(),  

            'recordsFiltered': paginator.count,

            'data': data  

        }

        return JsonResponse(response_data)

    

# ----------------------------------------------------------------- NATIONALITY CRUD ----------------------------------------------------------------------------------



class NationalityCreateView(SuperUserRequiredMixin,CreateView):

    model = models.Nationality

    form_class = forms.NationalityForm

    template_name = "adminapp/nationality_add.html"

    success_url = reverse_lazy("adminapp:nationality_list")

    

    def form_valid(self, form):

        form

        messages.success(self.request,"Nationality Added Successfully")

        return super().form_valid(form)

    

    def form_invalid(self, form):

        response = super().form_invalid(form)

        messages.error(self.request,"Error, Try After Sometime")

        return response

    

class NationalityListView(SuperUserRequiredMixin,ListView):

    model = models.Nationality

    template_name = "adminapp/nationality_list.html"

    context_object_name = "nationality_data"

    

    def get_queryset(self):

        qs = super().get_queryset()

        qs = self.model.objects.order_by('-id')

        return qs

    

class NationalityUpdateView(SuperUserRequiredMixin,UpdateView):

    model = models.Nationality

    form_class = forms.NationalityForm

    template_name = "adminapp/nationality_update.html"

    success_url = reverse_lazy("adminapp:nationality_list")

    

    def form_valid(self, form):

        form

        messages.success(self.request,"Nationality Updated Successfully")

        return super().form_valid(form)

    

    def form_invalid(self, form):

        response = super().form_invalid(form)

        messages.error(self.request,"Error, Try After Sometime")

        return response

    

class NationalityDeleteView(SuperUserRequiredMixin,DeleteView):

    model = models.Nationality

    template_name = "adminapp/nationality_list.html"

    success_url = reverse_lazy("adminapp:nationality_list")

    

    def form_valid(self, form):

        form

        messages.success(self.request,"Nationality Deleted Successfully")

        return super().form_valid(form) 

    

    def form_invalid(self, form):

        response = super().form_invalid(form)

        messages.error(self.request,"Error, Try After Sometime")

        return response

    

class NationalityDataTableAjaxView(SuperUserRequiredMixin,DataTableMixin,View):

    model = models.Nationality

    queryset = models.Nationality.objects.all().order_by('-id')

    

    def _get_actions(self, obj):

        """Get action buttons w/links."""

        return f'<a href="{obj.get_update_url()}" title="Edit" class="btn btn-primary btn-xs"><i class="fa fa-edit"></i></a> <a data-title="{obj}" title="Delete" onclick="showDeletemodal({obj.id})" data-bs-toggle="modal" class="btn btn-danger btn-xs btn-delete"><i class="fa fa-trash" style="color:white";></i></a>'

    def filter_queryset(self, qs):

        """Return the list of items for this view."""

        start_date = self.request.GET.get('start_date')

        end_date = self.request.GET.get('end_date')

        if self.search:

            return qs.filter(

                #  Q(state__icontains=self.search) |

                Q(name__icontains=self.search)

            )

        if start_date and end_date:

            start_date = parse_date(start_date)

            end_date = parse_date(end_date)

            qs = qs.filter(created_at__gte=start_date, created_at__lte=end_date)

            return qs

        return qs

    def prepare_results(self, qs,start_index):

        data = []

        for index,o in enumerate(qs):

            global_index = start_index + index + 1

            data.append({

                'id': global_index,

                'name': o.name,

                'actions': self._get_actions(o)

            })

        return data

    def get(self, request, *args, **kwargs):

        start = int(request.GET.get('start', 0))  

        length = int(request.GET.get('length', 10))

        queryset = self.filter_queryset(self.queryset)

        paginator = Paginator(queryset, length)

        page_number = (start // length) + 1  

        paginated_queryset = paginator.get_page(page_number)

        data = self.prepare_results(paginated_queryset,start)

        response_data = {

            'draw': int(request.GET.get('draw', 0)),  

            'recordsTotal': queryset.count(),  

            'recordsFiltered': paginator.count,

            'data': data  

        }

        return JsonResponse(response_data)

    



# ----------------------------------------------------------------- CASTE CRUD ----------------------------------------------------------------------------------



class CasteCreateView(SuperUserRequiredMixin,CreateView):

    model = models.Caste

    form_class = forms.CasteForm

    template_name = "adminapp/caste_add.html"

    success_url = reverse_lazy("adminapp:caste_list")

    

    def form_valid(self, form):

        form

        messages.success(self.request,'Caste Created Successfully')

        return super().form_valid(form)

    

    def form_invalid(self, form):

        response = super().form_invalid(form)

        messages.error(self.request,'Error, Please Try Again')

        return response

    

class CasteListView(SuperUserRequiredMixin,ListView):

    model = models.Caste

    template_name = "adminapp/caste_list.html"

    context_object_name = "caste_data"

    

    def get_queryset(self):

        qs = super().get_queryset()

        qs = self.model.objects.order_by('-id')

        return qs

    

class CasteUpdateView(SuperUserRequiredMixin,UpdateView):

    model = models.Caste

    form_class = forms.CasteForm

    template_name = "adminapp/caste_update.html"

    success_url = reverse_lazy("adminapp:caste_list")

    

    def form_valid(self, form):

        form

        messages.success(self.request,'Caste Updated Successfully')

        return super().form_valid(form)

    

    def form_invalid(self, form):

        response = super().form_invalid(form)

        messages.error(self.request,'Error, Please Try Again')

        return response

    

class CasteDeleteView(SuperUserRequiredMixin,DeleteView):

    model = models.Caste

    template_name = "adminapp/caste_list.html"

    success_url = reverse_lazy("adminapp:caste_list")

    

    def form_valid(self, form):

        form

        messages.success(self.request,'Caste Deleted Successfully')

        return super().form_valid(form)

    

    def form_invalid(self, form):

        response = super().form_invalid(form)

        messages.error(self.request,'Error, Please Try Again')

        return response

    

class CasteDataTableAjaxView(SuperUserRequiredMixin,DataTableMixin,View):

    model = models.Caste

    queryset = models.Caste.objects.all().order_by('-id')

    

    def _get_actions(self, obj):

        """Get action buttons w/links."""

        return f'<a href="{obj.get_update_url()}" title="Edit" class="btn btn-primary btn-xs"><i class="fa fa-edit"></i></a> <a data-title="{obj}" title="Delete" onclick="showDeletemodal({obj.id})" data-bs-toggle="modal" class="btn btn-danger btn-xs btn-delete"><i class="fa fa-trash" style="color:white";></i></a>'

    def filter_queryset(self, qs):

        """Return the list of items for this view."""

        start_date = self.request.GET.get('start_date')

        end_date = self.request.GET.get('end_date')

        if self.search:

            return qs.filter(

                #  Q(state__icontains=self.search) |

                Q(name__icontains=self.search)

            )

        if start_date and end_date:

            start_date = parse_date(start_date)

            end_date = parse_date(end_date)

            qs = qs.filter(created_at__gte=start_date, created_at__lte=end_date)

            return qs

        return qs

    def prepare_results(self, qs,start_index):

        data = []

        for index,o in enumerate(qs):

            global_index = start_index + index + 1

            data.append({

                'id': global_index,

                'name': o.name,

                'actions': self._get_actions(o)

            })

        return data

    def get(self, request, *args, **kwargs):

        start = int(request.GET.get('start', 0))  

        length = int(request.GET.get('length', 10))

        queryset = self.filter_queryset(self.queryset)

        paginator = Paginator(queryset, length)

        page_number = (start // length) + 1  

        paginated_queryset = paginator.get_page(page_number)

        data = self.prepare_results(paginated_queryset,start)

        response_data = {

            'draw': int(request.GET.get('draw', 0)),  

            'recordsTotal': queryset.count(),  

            'recordsFiltered': paginator.count,

            'data': data  

        }

        return JsonResponse(response_data)



# ----------------------------------------------------------------- RELIGION CRUD ----------------------------------------------------------------------------------



class ReligionCreateView(SuperUserRequiredMixin,CreateView):

    model = models.Religion

    form_class = forms.ReligionForm

    template_name = "adminapp/religion_add.html"

    success_url = reverse_lazy("adminapp:religion_list")

    

    def form_valid(self, form):

        form

        messages.success(self.request,"Religion Added Successfully")

        return super().form_valid(form)

    

    def form_invalid(self, form):

        response = super().form_invalid(form)

        messages.error(self.request,'Error, Please Try Again')

        return response

    

class ReligionListView(SuperUserRequiredMixin,ListView):

    model = models.Religion

    template_name = "adminapp/religion_list.html"

    context_object_name = "religion_data"

    

    def get_queryset(self):

        qs = super().get_queryset()

        qs = self.model.objects.order_by('-id')

        return qs

    

class ReligionUpdateView(SuperUserRequiredMixin,UpdateView):

    model = models.Religion

    form_class = forms.ReligionForm

    template_name = "adminapp/religion_update.html"

    success_url = reverse_lazy("adminapp:religion_list")

    

    def form_valid(self, form):

        form

        messages.success(self.request,"Religion Updated Successfully")

        return super().form_valid(form)

    

    def form_invalid(self, form):

        response = super().form_invalid(form)

        messages.error(self.request,'Error, Please Try Again')

        return response

    

class ReligionDeleteView(SuperUserRequiredMixin,DeleteView):

    model = models.Religion

    template_name = "adminapp/religion_list.html"

    success_url = reverse_lazy("adminapp:religion_list")

 

    def form_valid(self, form):

        form

        messages.success(self.request,"Religion Deleted Successfully")

        return super().form_valid(form)

    

    def form_invalid(self, form):

        response = super().form_invalid(form)

        messages.error(self.request,'Error, Please Try Again')

        return response

    

class ReligionDataTableAjaxView(SuperUserRequiredMixin,DataTableMixin,View):

    model = models.Religion

    queryset = models.Religion.objects.all().order_by('-id')

    

    def _get_actions(self, obj):

        """Get action buttons w/links."""

        return f'<a href="{obj.get_update_url()}" title="Edit" class="btn btn-primary btn-xs"><i class="fa fa-edit"></i></a> <a data-title="{obj}" title="Delete" onclick="showDeletemodal({obj.id})" data-bs-toggle="modal" class="btn btn-danger btn-xs btn-delete"><i class="fa fa-trash" style="color:white";></i></a>'

    def filter_queryset(self, qs):

        """Return the list of items for this view."""

        start_date = self.request.GET.get('start_date')

        end_date = self.request.GET.get('end_date')

        if self.search:

            return qs.filter(

                #  Q(state__icontains=self.search) |

                Q(name__icontains=self.search)

            )

        if start_date and end_date:

            start_date = parse_date(start_date)

            end_date = parse_date(end_date)

            qs = qs.filter(created_at__gte=start_date, created_at__lte=end_date)

            return qs

        return qs

    def prepare_results(self, qs,start_index):

        data = []

        for index,o in enumerate(qs):

            global_index = start_index + index + 1

            data.append({

                'id': global_index,

                'name': o.name,

                'actions': self._get_actions(o)

            })

        return data

    def get(self, request, *args, **kwargs):

        start = int(request.GET.get('start', 0))  

        length = int(request.GET.get('length', 10))

        queryset = self.filter_queryset(self.queryset)

        paginator = Paginator(queryset, length)

        page_number = (start // length) + 1  

        paginated_queryset = paginator.get_page(page_number)

        data = self.prepare_results(paginated_queryset,start)

        response_data = {

            'draw': int(request.GET.get('draw', 0)),  

            'recordsTotal': queryset.count(),  

            'recordsFiltered': paginator.count,

            'data': data  

        }

        return JsonResponse(response_data)



  

    

# ----------------------------------------------------------------- STUDENT_HOUSE CRUD ----------------------------------------------------------------------------------



class StudentHouseCreateView(SuperUserRequiredMixin,CreateView):

    model = models.StudentHouse

    form_class = forms.StudentHouseForm

    template_name = "adminapp/studenthouse_add.html"

    success_url = reverse_lazy("adminapp:studenthouse_list")

    

    def form_valid(self, form):

        form

        messages.success(self.request,"Student House Added Successfully")

        return super().form_valid(form)

    

    def form_invalid(self, form):

        response = super().form_invalid(form)

        messages.error(self.request,'Error, Please Try Again')

        return response

    

class StudentHouseListView(SuperUserRequiredMixin,ListView):

    model = models.StudentHouse

    template_name = "adminapp/studenthouse_list.html"

    context_object_name = "studenthouse_data"

    

    def get_queryset(self):

        qs = super().get_queryset()

        qs = self.model.objects.order_by('-id')

        return qs

    

class StudentHouseUpdateView(SuperUserRequiredMixin,UpdateView):

    model = models.StudentHouse

    form_class = forms.StudentHouseForm

    template_name = "adminapp/studenthouse_update.html"

    success_url = reverse_lazy("adminapp:studenthouse_list")

    

    def form_valid(self, form):

        form

        messages.success(self.request,"Student House Updated Successfully")

        return super().form_valid(form)

    

    def form_invalid(self, form):

        response = super().form_invalid(form)

        messages.error(self.request,'Error, Please Try Again')

        return response

    

class StudentHouseDeleteView(SuperUserRequiredMixin,DeleteView):

    model = models.StudentHouse

    template_name = "adminapp/studenthouse_list.html"

    success_url = reverse_lazy("adminapp:studenthouse_list")

    

    def form_valid(self, form):

        form

        messages.success(self.request,"Student House Deleted Successfully")

        return super().form_valid(form)



    def form_invalid(self, form):

        response = super().form_invalid(form)

        messages.error(self.request,'Error, Please Try Again')

        return response

    

class StudentHouseDataTableAjaxView(SuperUserRequiredMixin,DataTableMixin,View):

    model = models.StudentHouse

    queryset = models.StudentHouse.objects.all().order_by('-id')

    

    def _get_actions(self, obj):

        """Get action buttons w/links."""

        return f'<a href="{obj.get_update_url()}" title="Edit" class="btn btn-primary btn-xs"><i class="fa fa-edit"></i></a> <a data-title="{obj}" title="Delete" onclick="showDeletemodal({obj.id})" data-bs-toggle="modal" class="btn btn-danger btn-xs btn-delete"><i class="fa fa-trash" style="color:white";></i></a>'

    def filter_queryset(self, qs):

        """Return the list of items for this view."""

        start_date = self.request.GET.get('start_date')

        end_date = self.request.GET.get('end_date')

        if self.search:

            return qs.filter(

                #  Q(state__icontains=self.search) |

                Q(name__icontains=self.search)

            )

        if start_date and end_date:

            start_date = parse_date(start_date)

            end_date = parse_date(end_date)

            qs = qs.filter(created_at__gte=start_date, created_at__lte=end_date)

            return qs

        return qs

    def prepare_results(self, qs,start_index):

        data = []

        for index,o in enumerate(qs):

            global_index = start_index + index + 1

            data.append({

                'id': global_index,

                'name': o.name,

                'actions': self._get_actions(o)

            })

        return data

    def get(self, request, *args, **kwargs):

        start = int(request.GET.get('start', 0))  

        length = int(request.GET.get('length', 10))

        queryset = self.filter_queryset(self.queryset)

        paginator = Paginator(queryset, length)

        page_number = (start // length) + 1  

        paginated_queryset = paginator.get_page(page_number)

        data = self.prepare_results(paginated_queryset,start)

        response_data = {

            'draw': int(request.GET.get('draw', 0)),  

            'recordsTotal': queryset.count(),  

            'recordsFiltered': paginator.count,

            'data': data  

        }

        return JsonResponse(response_data)





# ----------------------------------------------------------------- BLOOD_GROUP CRUD ----------------------------------------------------------------------------------



class BloodGroupCreateView(SuperUserRequiredMixin,CreateView):

    model = models.BloodGroup

    form_class = forms.BloodGroupForm

    template_name = "adminapp/bloodgroup_add.html"

    success_url = reverse_lazy("adminapp:bloodgroup_list")

    

    def form_valid(self, form):

        form

        messages.success(self.request,"Blood Group Added Successfully")

        return super().form_valid(form)

    

    def form_invalid(self, form):

        response = super().form_invalid(form)

        messages.error(self.request,'Error, Please Try Again')

        return response

    

class BloodGroupListView(SuperUserRequiredMixin,ListView):

    model = models.BloodGroup

    template_name = "adminapp/bloodgroup_list.html"

    context_object_name = "bloodgroup_data"

    

    def get_queryset(self):

        qs = super().get_queryset()

        qs = self.model.objects.order_by('-id')

        return qs

    

class BloodGroupUpdateView(SuperUserRequiredMixin,UpdateView):

    model = models.BloodGroup

    form_class = forms.BloodGroupForm

    template_name = "adminapp/bloodgroup_update.html"

    success_url = reverse_lazy("adminapp:bloodgroup_list")

    

    def form_valid(self, form):

        form

        messages.success(self.request,"Blood Group Updated Successfully")

        return super().form_valid(form)

    

    def form_invalid(self, form):

        response = super().form_invalid(form)

        messages.error(self.request,'Error, Please Try Again')

        return response

    

class BloodGroupDeleteView(SuperUserRequiredMixin,DeleteView):

    model = models.BloodGroup

    template_name = "adminapp/bloodgroup_list.html"

    success_url = reverse_lazy("adminapp:bloodgroup_list")

    

    def form_valid(self, form):

        form

        messages.success(self.request,"Blood Group Deleted Successfully")

        return super().form_valid(form)



    def form_invalid(self, form):

        response = super().form_invalid(form)

        messages.error(self.request,'Error, Please Try Again')

        return response



class BloodGroupDataTableAjaxView(SuperUserRequiredMixin,DataTableMixin,View):

    model = models.BloodGroup

    queryset = models.BloodGroup.objects.all().order_by('-id')

    

    def _get_actions(self, obj):

        """Get action buttons w/links."""

        return f'<a href="{obj.get_update_url()}" title="Edit" class="btn btn-primary btn-xs"><i class="fa fa-edit"></i></a> <a data-title="{obj}" title="Delete" onclick="showDeletemodal({obj.id})" data-bs-toggle="modal" class="btn btn-danger btn-xs btn-delete"><i class="fa fa-trash" style="color:white";></i></a>'

    def filter_queryset(self, qs):

        """Return the list of items for this view."""

        start_date = self.request.GET.get('start_date')

        end_date = self.request.GET.get('end_date')

        if self.search:

            return qs.filter(

                #  Q(state__icontains=self.search) |

                Q(name__icontains=self.search)

            )

        if start_date and end_date:

            start_date = parse_date(start_date)

            end_date = parse_date(end_date)

            qs = qs.filter(created_at__gte=start_date, created_at__lte=end_date)

            return qs

        return qs

    def prepare_results(self, qs,start_index):

        data = []

        for index,o in enumerate(qs):

            global_index = start_index + index + 1

            data.append({

                'id': global_index,

                'name': o.name,

                'actions': self._get_actions(o)

            })

        return data

    def get(self, request, *args, **kwargs):

        start = int(request.GET.get('start', 0))  

        length = int(request.GET.get('length', 10))

        queryset = self.filter_queryset(self.queryset)

        paginator = Paginator(queryset, length)

        page_number = (start // length) + 1  

        paginated_queryset = paginator.get_page(page_number)

        data = self.prepare_results(paginated_queryset,start)

        response_data = {

            'draw': int(request.GET.get('draw', 0)),  

            'recordsTotal': queryset.count(),  

            'recordsFiltered': paginator.count,

            'data': data  

        }

        return JsonResponse(response_data)



# ----------------------------------------------------------------- DESIGNATION CRUD ----------------------------------------------------------------------------------



class DesignationCreateView(SuperUserRequiredMixin,CreateView):

    model = models.Designation

    form_class = forms.DesignationForm

    template_name = "adminapp/designation_add.html"

    success_url = reverse_lazy("adminapp:designation_list")

    

    def form_valid(self, form):

        form

        messages.success(self.request,"Designation Added Successfully")

        return super().form_valid(form)

    

    def form_invalid(self, form):

        response = super().form_invalid(form)

        messages.error(self.request,'Error, Please Try Again')

        return response

    

class DesignationListView(SuperUserRequiredMixin,ListView):

    model = models.Designation

    template_name = "adminapp/designation_list.html"

    context_object_name = "designation_data"

    

    def get_queryset(self):

        qs = super().get_queryset()

        qs = self.model.objects.order_by('-id')

        return qs

    

class DesignationUpdateView(SuperUserRequiredMixin,UpdateView):

    model = models.Designation

    form_class = forms.DesignationForm

    template_name = "adminapp/designation_update.html"

    success_url = reverse_lazy("adminapp:designation_list")

    

    def form_valid(self, form):

        form

        messages.success(self.request,"Designation Updated Successfully")

        return super().form_valid(form)

    

    def form_invalid(self, form):

        response = super().form_invalid(form)

        messages.error(self.request,'Error, Please Try Again')

        return response

    

class DesignationDeleteView(SuperUserRequiredMixin,DeleteView):

    model = models.Designation

    template_name = "adminapp/designation_list.html"

    success_url = reverse_lazy("adminapp:designation_list")



    def form_valid(self, form):

        form

        messages.success(self.request,"Designation Deleted Successfully")

        return super().form_valid(form)

    

    def form_invalid(self, form):

        response = super().form_invalid(form)

        messages.error(self.request,'Error, Please Try Again')

        return response

    

class DesignationDataTableAjaxView(SuperUserRequiredMixin,DataTableMixin,View):

    model = models.Designation

    queryset = models.Designation.objects.all().order_by('-id')

    

    def _get_actions(self, obj):

        """Get action buttons w/links."""

        return f'<a href="{obj.get_update_url()}" title="Edit" class="btn btn-primary btn-xs"><i class="fa fa-edit"></i></a> <a data-title="{obj}" title="Delete" onclick="showDeletemodal({obj.id})" data-bs-toggle="modal" class="btn btn-danger btn-xs btn-delete"><i class="fa fa-trash" style="color:white";></i></a>'

    def filter_queryset(self, qs):

        """Return the list of items for this view."""

        start_date = self.request.GET.get('start_date')

        end_date = self.request.GET.get('end_date')

        if self.search:

            return qs.filter(

                #  Q(state__icontains=self.search) |

                Q(name__icontains=self.search)

            )

        if start_date and end_date:

            start_date = parse_date(start_date)

            end_date = parse_date(end_date)

            qs = qs.filter(created_at__gte=start_date, created_at__lte=end_date)

            return qs

        return qs

    def prepare_results(self, qs,start_index):

        data = []

        for index,o in enumerate(qs):

            global_index = start_index + index + 1

            data.append({

                'id': global_index,

                'name': o.name,

                'actions': self._get_actions(o)

            })

        return data

    def get(self, request, *args, **kwargs):

        start = int(request.GET.get('start', 0))  

        length = int(request.GET.get('length', 10))

        queryset = self.filter_queryset(self.queryset)

        paginator = Paginator(queryset, length)

        page_number = (start // length) + 1  

        paginated_queryset = paginator.get_page(page_number)

        data = self.prepare_results(paginated_queryset,start)

        response_data = {

            'draw': int(request.GET.get('draw', 0)),  

            'recordsTotal': queryset.count(),  

            'recordsFiltered': paginator.count,

            'data': data  

        }

        return JsonResponse(response_data)



    

# ----------------------------------------------------------------- POSITION CRUD ----------------------------------------------------------------------------------



class PositionCreateView(SuperUserRequiredMixin,CreateView):

    model = models.Position

    form_class = forms.PositionForm

    template_name = "adminapp/position_add.html"

    success_url = reverse_lazy("adminapp:position_list")

    

    def form_valid(self, form):

        form

        messages.success(self.request,"Position Added Successfully")

        return super().form_valid(form)

    

    def form_invalid(self, form):

        response = super().form_invalid(form)

        messages.error(self.request,'Error, Please Try Again')

        return response

    

class PositionListView(SuperUserRequiredMixin,ListView):

    model = models.Position

    template_name = "adminapp/position_list.html"

    context_object_name = "position_data"

    

    def get_queryset(self):

        qs = super().get_queryset()

        qs = self.model.objects.order_by('-id')

        return qs

    

class PositionUpdateView(SuperUserRequiredMixin,UpdateView):

    model = models.Position

    form_class = forms.PositionForm

    template_name = "adminapp/position_update.html"

    success_url = reverse_lazy("adminapp:position_list")

    

    def form_valid(self, form):

        form

        messages.success(self.request,"Position Updated Successfully")

        return super().form_valid(form)

    

    def form_invalid(self, form):

        response = super().form_invalid(form)

        messages.error(self.request,'Error, Please Try Again')

        return response

    

class PositionDeleteView(SuperUserRequiredMixin,DeleteView):

    model = models.Position

    template_name = "adminapp/position_list.html"

    success_url = reverse_lazy("adminapp:position_list")

    

    def form_valid(self, form):

        form

        messages.success(self.request,"Position Deleted Successfully")

        return super().form_valid(form)



    def form_invalid(self, form):

        response = super().form_invalid(form)

        messages.error(self.request,'Error, Please Try Again')

        return response



class PositionDataTableAjaxView(SuperUserRequiredMixin,DataTableMixin,View):

    model = models.Position

    queryset = models.Position.objects.all().order_by('-id')

    

    def _get_actions(self, obj):

        """Get action buttons w/links."""

        return f'<a href="{obj.get_update_url()}" title="Edit" class="btn btn-primary btn-xs"><i class="fa fa-edit"></i></a> <a data-title="{obj}" title="Delete" onclick="showDeletemodal({obj.id})" data-bs-toggle="modal" class="btn btn-danger btn-xs btn-delete"><i class="fa fa-trash" style="color:white";></i></a>'

    def filter_queryset(self, qs):

        """Return the list of items for this view."""

        start_date = self.request.GET.get('start_date')

        end_date = self.request.GET.get('end_date')

        if self.search:

            return qs.filter(

                #  Q(state__icontains=self.search) |

                Q(name__icontains=self.search)

            )

        if start_date and end_date:

            start_date = parse_date(start_date)

            end_date = parse_date(end_date)

            qs = qs.filter(created_at__gte=start_date, created_at__lte=end_date)

            return qs

        return qs

    def prepare_results(self, qs,start_index):

        data = []

        for index,o in enumerate(qs):

            global_index = start_index + index + 1

            data.append({

                'id': global_index,

                'name': o.name,

                'actions': self._get_actions(o)

            })

        return data

    def get(self, request, *args, **kwargs):

        start = int(request.GET.get('start', 0))  

        length = int(request.GET.get('length', 10))

        queryset = self.filter_queryset(self.queryset)

        paginator = Paginator(queryset, length)

        page_number = (start // length) + 1  

        paginated_queryset = paginator.get_page(page_number)

        data = self.prepare_results(paginated_queryset,start)

        response_data = {

            'draw': int(request.GET.get('draw', 0)),  

            'recordsTotal': queryset.count(),  

            'recordsFiltered': paginator.count,

            'data': data  

        }

        return JsonResponse(response_data)



# ----------------------------------------------------------------- HOLIDAY CRUD ----------------------------------------------------------------------------------



class HolidayCreateView(SuperUserRequiredMixin,CreateView):

    model = models.Holidays

    form_class = forms.HolidaysForm

    template_name = "adminapp/holiday_add.html"

    success_url = reverse_lazy("adminapp:holiday_list")

    

    def form_valid(self, form):

        form

        messages.success(self.request,"Holiday Added Successfully")

        return super().form_valid(form)

    

    def form_invalid(self, form):

        response = super().form_invalid(form)

        messages.error(self.request,'Error, Please Try Again')

        return response

    

class HolidayListView(SuperUserRequiredMixin,ListView):

    model = models.Holidays

    template_name = "adminapp/holiday_list.html"

    context_object_name = "holiday_data"

    

    def get_queryset(self):

        qs = super().get_queryset()

        qs = self.model.objects.order_by('-id')

        return qs

    

class HolidayUpdateView(SuperUserRequiredMixin,UpdateView):

    model = models.Holidays

    form_class = forms.HolidaysForm

    template_name = "adminapp/holiday_update.html"

    success_url = reverse_lazy("adminapp:holiday_list")

    

    def form_valid(self, form):

        form

        messages.success(self.request,"Holiday Updated Successfully")

        return super().form_valid(form)

    

    def form_invalid(self, form):

        response = super().form_invalid(form)

        messages.error(self.request,'Error, Please Try Again')

        return response

    

class HolidayDeleteView(SuperUserRequiredMixin,DeleteView):

    model = models.Holidays

    template_name = "adminapp/holiday_list.html"

    success_url = reverse_lazy("adminapp:holiday_list")



    def form_valid(self, form):

        form

        messages.success(self.request,"Holiday Deleted Successfully")

        return super().form_valid(form)

    

    def form_invalid(self, form):

        response = super().form_invalid(form)

        messages.error(self.request,'Error, Please Try Again')

        return response



class HolidaysDataTableAjaxView(SuperUserRequiredMixin,DataTableMixin,View):

    model = models.Holidays

    queryset = models.Holidays.objects.all().order_by('-id')

    

    def _get_actions(self, obj):

        """Get action buttons w/links."""

        return f'<a href="{obj.get_update_url()}" title="Edit" class="btn btn-primary btn-xs"><i class="fa fa-edit"></i></a> <a data-title="{obj}" title="Delete" onclick="showDeletemodal({obj.id})" data-bs-toggle="modal" class="btn btn-danger btn-xs btn-delete"><i class="fa fa-trash" style="color:white";></i></a>'

    def filter_queryset(self, qs):

        """Return the list of items for this view."""

        start_date = self.request.GET.get('start_date')

        end_date = self.request.GET.get('end_date')

        if self.search:

            return qs.filter(

                #  Q(state__icontains=self.search) |

                Q(name__icontains=self.search) |

                Q(description__icontains=self.search) 

            )

        if start_date and end_date:

            start_date = parse_date(start_date)

            end_date = parse_date(end_date)

            qs = qs.filter(created_at__gte=start_date, created_at__lte=end_date)

            return qs

        return qs

    def prepare_results(self, qs,start_index):

        data = []

        for index,o in enumerate(qs):

            global_index = start_index + index + 1

            data.append({

                'id': global_index,

                'name': o.name,

                'date': o.date.date() if o.date else '',

                'description': o.description,

                'actions': self._get_actions(o)

            })

        return data

    def get(self, request, *args, **kwargs):

        start = int(request.GET.get('start', 0))  

        length = int(request.GET.get('length', 10))

        queryset = self.filter_queryset(self.queryset)

        paginator = Paginator(queryset, length)

        page_number = (start // length) + 1  

        paginated_queryset = paginator.get_page(page_number)

        data = self.prepare_results(paginated_queryset,start)

        response_data = {

            'draw': int(request.GET.get('draw', 0)),  

            'recordsTotal': queryset.count(),  

            'recordsFiltered': paginator.count,

            'data': data  

        }

        return JsonResponse(response_data)

    

# ----------------------------------------------------------------- EVENT CRUD ----------------------------------------------------------------------------------



class EventCreateView(SuperUserRequiredMixin,CreateView):

    model = models.Events

    form_class = forms.EventsForm

    template_name = "adminapp/event_add.html"

    success_url = reverse_lazy("adminapp:event_list")

    

    def form_valid(self, form):

        form

        messages.success(self.request,"Event Added Successfully")

        return super().form_valid(form)

    

    def form_invalid(self, form):

        response = super().form_invalid(form)

        messages.error(self.request,'Error, Please Try Again')

        return response

    

class EventListView(SuperUserRequiredMixin,ListView):

    model = models.Events

    template_name = "adminapp/event_list.html"

    context_object_name = "event_data"

    

    def get_queryset(self):

        qs = super().get_queryset()

        qs = self.model.objects.order_by('-id')

        return qs

    

class EventUpdateView(SuperUserRequiredMixin,UpdateView):

    model = models.Events

    form_class = forms.EventsForm

    template_name = "adminapp/event_update.html"

    success_url = reverse_lazy("adminapp:event_list")

    

    def form_valid(self, form):
        event = self.get_object()

        for field in ['image']:
            new_file = form.cleaned_data.get(field)
            old_file = getattr(event, field)

            if new_file and old_file and new_file != old_file:
                old_path = os.path.join(settings.MEDIA_ROOT, str(old_file))
                if os.path.isfile(old_path):
                    os.remove(old_path)

        messages.success(self.request,"Event Updated Successfully")

        return super().form_valid(form)

    

    def form_invalid(self, form):

        response = super().form_invalid(form)

        messages.error(self.request,'Error, Please Try Again')

        return response

    

class EventDeleteView(SuperUserRequiredMixin,DeleteView):

    model = models.Events

    template_name = "adminapp/event_list.html"

    success_url = reverse_lazy("adminapp:event_list")

    

    def form_valid(self, form):

        event = self.get_object()
        
        for field in ['image']:
            file = getattr(event, field)
            if file:
                file_path = os.path.join(settings.MEDIA_ROOT, str(file))
                if os.path.isfile(file_path):
                    os.remove(file_path)

        messages.success(self.request,"Event Deleted Successfully")

        return super().form_valid(form)



    def form_invalid(self, form):

        response = super().form_invalid(form)

        messages.error(self.request,'Error, Please Try Again')

        return response



class EventsDataTableAjaxView(SuperUserRequiredMixin,DataTableMixin,View):

    model = models.Events

    queryset = models.Events.objects.all().order_by('-id')

    

    def _get_actions(self, obj):

        """Get action buttons w/links."""

        return f'<a href="{obj.get_update_url()}" title="Edit" class="btn btn-primary btn-xs"><i class="fa fa-edit"></i></a> <a data-title="{obj}" title="Delete" onclick="showDeletemodal({obj.id})" data-bs-toggle="modal" class="btn btn-danger btn-xs btn-delete"><i class="fa fa-trash" style="color:white";></i></a>'

    def filter_queryset(self, qs):

        """Return the list of items for this view."""

        start_date = self.request.GET.get('start_date')

        end_date = self.request.GET.get('end_date')

        if self.search:

            return qs.filter(

                #  Q(state__icontains=self.search) |

                Q(name__icontains=self.search) |

                Q(location__icontains=self.search) |

                Q(description__icontains=self.search) 

            )

        if start_date and end_date:

            start_date = parse_date(start_date)

            end_date = parse_date(end_date)

            qs = qs.filter(created_at__gte=start_date, created_at__lte=end_date)

            return qs

        return qs

    def prepare_results(self, qs,start_index):

        data = []

        for index,o in enumerate(qs):

            global_index = start_index + index + 1

            timing = f"{o.start_time if o.start_time else '-'} : {o.end_time if o.end_time else '-'}" 

            image_data = o.image.url if o.image else None

            data.append({

                'id': global_index,

                'name': o.name,

                'date': o.date.strftime('%Y-%m-%d') if o.date else '',

                'timing': timing,

                'location': o.location,

                'description': o.description,

                'image': image_data,

                'actions': self._get_actions(o)

            })

        return data

    def get(self, request, *args, **kwargs):

        start = int(request.GET.get('start', 0))  

        length = int(request.GET.get('length', 10))

        queryset = self.filter_queryset(self.queryset)

        paginator = Paginator(queryset, length)

        page_number = (start // length) + 1  

        paginated_queryset = paginator.get_page(page_number)

        data = self.prepare_results(paginated_queryset,start)

        response_data = {

            'draw': int(request.GET.get('draw', 0)),  

            'recordsTotal': queryset.count(),  

            'recordsFiltered': paginator.count,

            'data': data  

        }

        return JsonResponse(response_data)

    

# ----------------------------------------------------------------- ASSIGNMENT CRUD ----------------------------------------------------------------------------------



class AssignmentCreateView(SuperUserRequiredMixin,CreateView):

    model = models.Assignment

    form_class = forms.AssignmentForm

    template_name = "adminapp/assignment_add.html"

    success_url = reverse_lazy("adminapp:assignment_list")

    

    def get_context_data(self, **kwargs):

        context = super().get_context_data(**kwargs)

        context["standard"] = models.Standard.objects.all() 

        context["course"] = models.Course.objects.all() 

        return context

    

    def form_valid(self, form):

        obj = form.save()

        files = self.request.FILES.getlist('document')  

        for f in files:

            models.AssignmentDocument.objects.create(assignment=obj, document=f)



        messages.success(self.request,"Assignment Added Successfully")

        return super().form_valid(form)

    

    def form_invalid(self, form):

        response = super().form_invalid(form)

        messages.error(self.request,'Error, Please Try Again')

        return response

    

class AssignmentListView(SuperUserRequiredMixin,ListView):

    model = models.Assignment

    template_name = "adminapp/assignment_list.html"

    context_object_name = "assignment_data"

    

    def get_queryset(self):

        qs = super().get_queryset()

        qs = self.model.objects.order_by('-id')

        return qs

    

class AssignmentUpdateView(SuperUserRequiredMixin,UpdateView):

    model = models.Assignment

    form_class = forms.AssignmentForm

    template_name = "adminapp/assignment_update.html"

    success_url = reverse_lazy("adminapp:assignment_list")

    

    def get_context_data(self, **kwargs):

        context = super().get_context_data(**kwargs)

        context["standard"] = models.Standard.objects.all() 

        context["course"] = models.Course.objects.all() 

        return context

    

    def form_valid(self, form):

        obj = form.save()

        files = self.request.FILES.getlist('document')  

        if files: 
            models.AssignmentDocument.objects.filter(assignment=obj).delete()
            for f in files:
                models.AssignmentDocument.objects.create(assignment=obj, document=f)


        messages.success(self.request,"Assignment Updated Successfully")

        return super().form_valid(form)

    

    def form_invalid(self, form):

        response = super().form_invalid(form)

        messages.error(self.request,'Error, Please Try Again')

        return response

    

class AssignmentDeleteView(SuperUserRequiredMixin,DeleteView):

    model = models.Assignment

    template_name = "adminapp/assignment_list.html"

    success_url = reverse_lazy("adminapp:assignment_list")



    def form_valid(self, form):

        form

        messages.success(self.request,"Assignment Deleted Successfully")

        return super().form_valid(form)



    def form_invalid(self, form):

        response = super().form_invalid(form)

        messages.error(self.request,'Error, Please Try Again')

        return response

    

class AssignmentDataTableAjaxView(SuperUserRequiredMixin,DataTableMixin,View):

    model = models.Assignment

    queryset = models.Assignment.objects.all().order_by('-id')

    

    def _get_actions(self, obj):

        """Get action buttons w/links."""

        return f'<a href="{obj.get_update_url()}" title="Edit" class="btn btn-primary btn-xs"><i class="fa fa-edit"></i></a> <a data-title="{obj}" title="Delete" onclick="showDeletemodal({obj.id})" data-bs-toggle="modal" class="btn btn-danger btn-xs btn-delete"><i class="fa fa-trash" style="color:white";></i></a>'

    def filter_queryset(self, qs):

        """Return the list of items for this view."""

        start_date = self.request.GET.get('start_date')

        end_date = self.request.GET.get('end_date')

        if self.search:

            return qs.filter(

                #  Q(state__icontains=self.search) |

                Q(name__icontains=self.search) |

                Q(standard__name__icontains=self.search) |

                Q(course__name__icontains=self.search) |

                Q(description__icontains=self.search) 

            )

        if start_date and end_date:

            start_date = parse_date(start_date)

            end_date = parse_date(end_date)

            qs = qs.filter(created_at__gte=start_date, created_at__lte=end_date)

            return qs

        return qs

    def prepare_results(self, qs,start_index):

        data = []

        for index,o in enumerate(qs):

            global_index = start_index + index + 1

            data.append({

                'id': global_index,

                'name': o.name,

                'standard': o.standard.name if o.standard else '',

                'course': o.course.name if o.course else '',

                'date': o.date.date() if o.date else '',

                'due_date': o.due_date.date() if o.due_date else '',

                'description': o.description,

                'actions': self._get_actions(o)

            })

        return data

    def get(self, request, *args, **kwargs):

        start = int(request.GET.get('start', 0))  

        length = int(request.GET.get('length', 10))

        queryset = self.filter_queryset(self.queryset)

        paginator = Paginator(queryset, length)

        page_number = (start // length) + 1  

        paginated_queryset = paginator.get_page(page_number)

        data = self.prepare_results(paginated_queryset,start)

        response_data = {

            'draw': int(request.GET.get('draw', 0)),  

            'recordsTotal': queryset.count(),  

            'recordsFiltered': paginator.count,

            'data': data  

        }

        return JsonResponse(response_data)

    

# ----------------------------------------------------------------- WORKSHEET CRUD ----------------------------------------------------------------------------------



class WorksheetCreateView(SuperUserRequiredMixin,CreateView):

    model = models.Worksheet

    form_class = forms.WorksheetForm

    template_name = "adminapp/worksheet_add.html"

    success_url = reverse_lazy("adminapp:worksheet_list")

    

    def get_context_data(self, **kwargs):

        context = super().get_context_data(**kwargs)

        context["standard"] = models.Standard.objects.all() 

        context["course"] = models.Course.objects.all() 

        return context



    def form_valid(self, form):

        form

        messages.success(self.request,"Worksheet Added Successfully")

        return super().form_valid(form)

    

    def form_invalid(self, form):

        response = super().form_invalid(form)

        messages.error(self.request,'Error, Please Try Again')

        return response

    

class WorksheetListView(SuperUserRequiredMixin,ListView):

    model = models.Worksheet

    template_name = "adminapp/worksheet_list.html"

    context_object_name = "worksheet_data"

    

    def get_queryset(self):

        qs = super().get_queryset()

        qs = self.model.objects.order_by('-id')

        return qs

    

class WorksheetUpdateView(SuperUserRequiredMixin,UpdateView):

    model = models.Worksheet

    form_class = forms.WorksheetForm

    template_name = "adminapp/worksheet_update.html"

    success_url = reverse_lazy("adminapp:worksheet_list")

    

    def get_context_data(self, **kwargs):

        context = super().get_context_data(**kwargs)

        context["standard"] = models.Standard.objects.all() 

        context["course"] = models.Course.objects.all() 

        return context

    

    def form_valid(self, form):

        form

        messages.success(self.request,"Worksheet Updated Successfully")

        return super().form_valid(form)

    

    def form_invalid(self, form):

        response = super().form_invalid(form)

        messages.error(self.request,'Error, Please Try Again')

        return response

    

class WorksheetDeleteView(SuperUserRequiredMixin,DeleteView):

    model = models.Worksheet

    template_name = "adminapp/worksheet_list.html"

    success_url = reverse_lazy("adminapp:worksheet_list")

    

    def form_valid(self, form):

        form

        messages.success(self.request,"Worksheet Deleted Successfully")

        return super().form_valid(form)



    def form_invalid(self, form):

        response = super().form_invalid(form)

        messages.error(self.request,'Error, Please Try Again')

        return response



class WorksheetDataTableAjaxView(SuperUserRequiredMixin,DataTableMixin,View):

    model = models.Worksheet

    queryset = models.Worksheet.objects.all().order_by('-id')

    

    def _get_actions(self, obj):

        """Get action buttons w/links."""

        return f'<a href="{obj.get_update_url()}" title="Edit" class="btn btn-primary btn-xs"><i class="fa fa-edit"></i></a> <a data-title="{obj}" title="Delete" onclick="showDeletemodal({obj.id})" data-bs-toggle="modal" class="btn btn-danger btn-xs btn-delete"><i class="fa fa-trash" style="color:white";></i></a>'

    def filter_queryset(self, qs):

        """Return the list of items for this view."""

        start_date = self.request.GET.get('start_date')

        end_date = self.request.GET.get('end_date')

        if self.search:

            return qs.filter(

                #  Q(state__icontains=self.search) |

                Q(name__icontains=self.search) |

                Q(standard__name__icontains=self.search) |

                Q(course__name__icontains=self.search) |

                Q(description__icontains=self.search) 

            )

        if start_date and end_date:

            start_date = parse_date(start_date)

            end_date = parse_date(end_date)

            qs = qs.filter(created_at__gte=start_date, created_at__lte=end_date)

            return qs

        return qs

    def prepare_results(self, qs,start_index):

        data = []

        for index,o in enumerate(qs):

            global_index = start_index + index + 1

            data.append({

                'id': global_index,

                'name': o.name,

                'standard': o.standard.name if o.standard else '',

                'course': o.course.name if o.course else '',

                'date': o.date.date() if o.date else '',

                'description': o.description,

                'actions': self._get_actions(o)

            })

        return data

    def get(self, request, *args, **kwargs):

        start = int(request.GET.get('start', 0))  

        length = int(request.GET.get('length', 10))

        queryset = self.filter_queryset(self.queryset)

        paginator = Paginator(queryset, length)

        page_number = (start // length) + 1  

        paginated_queryset = paginator.get_page(page_number)

        data = self.prepare_results(paginated_queryset,start)

        response_data = {

            'draw': int(request.GET.get('draw', 0)),  

            'recordsTotal': queryset.count(),  

            'recordsFiltered': paginator.count,

            'data': data  

        }

        return JsonResponse(response_data)

    

# ----------------------------------------------------------------- FEEDBACK CRUD ----------------------------------------------------------------------------------



class FeedbackCreateView(SuperUserRequiredMixin,CreateView):

    model = models.Feedback

    form_class = forms.FeedbackForm

    template_name = "adminapp/feedback_add.html"

    success_url = reverse_lazy("adminapp:feedback_list")

    

    def form_valid(self, form):

        form

        messages.success(self.request,"Feedback Added Successfully")

        return super().form_valid(form)

    

    def form_invalid(self, form):

        response = super().form_invalid(form)

        messages.error(self.request,'Error, Please Try Again')

        return response

    

class FeedbackListView(SuperUserRequiredMixin,ListView):

    model = models.Feedback

    template_name = "adminapp/feedback_list.html"

    context_object_name = "feedback_data"

    

    def get_queryset(self):

        qs = super().get_queryset()

        qs = self.model.objects.order_by('-id')

        return qs

    

class FeedbackDeleteView(SuperUserRequiredMixin,DeleteView):

    model = models.Feedback

    template_name = "adminapp/feedback_list.html"

    success_url = reverse_lazy("adminapp:feedback_list")

    

    def form_valid(self, form):

        form

        messages.success(self.request,"Feedback Deleted Successfully")

        return super().form_valid(form)



    def form_invalid(self, form):

        response = super().form_invalid(form)

        messages.error(self.request,'Error, Please Try Again')

        return response

    

class FeedbackDataTableAjaxView(SuperUserRequiredMixin,DataTableMixin,View):

    model = models.Feedback

    queryset = models.Feedback.objects.all().order_by('-id')

    

    def _get_actions(self, obj):

        """Get action buttons w/links."""

        return f' <a data-title="{obj}" title="Delete" onclick="showDeletemodal({obj.id})" data-bs-toggle="modal" class="btn btn-danger btn-xs btn-delete"><i class="fa fa-trash" style="color:white";></i></a>'

    def filter_queryset(self, qs):

        """Return the list of items for this view."""

        start_date = self.request.GET.get('start_date')

        end_date = self.request.GET.get('end_date')

        if self.search:

            return qs.filter(

                #  Q(state__icontains=self.search) |

                Q(name__icontains=self.search) |

                Q(type__icontains=self.search) |

                Q(description__icontains=self.search) 

            )

        if start_date and end_date:

            start_date = parse_date(start_date)

            end_date = parse_date(end_date)

            qs = qs.filter(created_at__gte=start_date, created_at__lte=end_date)

            return qs

        return qs

    def prepare_results(self, qs,start_index):

        data = []

        for index,o in enumerate(qs):

            global_index = start_index + index + 1

            data.append({

                'id': global_index,

                'date': o.date.strftime('%Y-%m-%d') if o.date else '',

                'name': o.name,

                'type': o.type,

                'description': o.description,

                'actions': self._get_actions(o)

            })

        return data

    def get(self, request, *args, **kwargs):

        start = int(request.GET.get('start', 0))  

        length = int(request.GET.get('length', 10))

        queryset = self.filter_queryset(self.queryset)

        paginator = Paginator(queryset, length)

        page_number = (start // length) + 1  

        paginated_queryset = paginator.get_page(page_number)

        data = self.prepare_results(paginated_queryset,start)

        response_data = {

            'draw': int(request.GET.get('draw', 0)),  

            'recordsTotal': queryset.count(),  

            'recordsFiltered': paginator.count,

            'data': data  

        }

        return JsonResponse(response_data)

   

# ----------------------------------------------------------------- STAFF CRUD ----------------------------------------------------------------------------------



class StaffCreateView(SuperUserRequiredMixin,CreateView):

    model = models.Staff

    form_class = forms.StaffForm

    template_name = "adminapp/staff_add.html"

    success_url = reverse_lazy("adminapp:staff_list")

    

    def get_context_data(self, **kwargs):

        context = super().get_context_data(**kwargs)

        context["nationality"] = models.Nationality.objects.all() 

        context["caste"] = models.Caste.objects.all() 

        context["religion"] = models.Religion.objects.all() 

        context["bloodgroup"] = models.BloodGroup.objects.all() 

        context["designation"] = models.Designation.objects.all()

        try:

            context["last_staff"] = models.Staff.objects.last()

        except:

            context[""] = None

        return context



    def form_valid(self, form):

        obj = form.save(commit=False)

        obj.is_registered = True

        obj.save()

        messages.success(self.request,"Staff Added Successfully")

        return super().form_valid(form)

    

    def form_invalid(self, form):

        response = super().form_invalid(form)

        messages.error(self.request,'Error, Please Try Again')

        return response

    

class StaffListView(SuperUserRequiredMixin,ListView):

    model = models.Staff

    template_name = "adminapp/staff_list.html"

    context_object_name = "staff_data"

    

    def get_queryset(self):

        qs = super().get_queryset()

        qs = self.model.objects.filter(is_registered=True).order_by('-id')

        return qs 



class StaffCareerListView(SuperUserRequiredMixin,ListView):

    model = models.Staff

    template_name = "adminapp/staffregistered_list.html"

    context_object_name = "staff_data"

    

    def get_queryset(self):

        qs = super().get_queryset()

        qs = self.model.objects.filter(is_registered=False).order_by('-id')

        return qs

    

class StaffUpdateView(SuperUserRequiredMixin,UpdateView):

    model = models.Staff

    form_class = forms.StaffForm

    template_name = "adminapp/staff_update.html"

    success_url = reverse_lazy("adminapp:staff_list")

    

    def get_context_data(self, **kwargs):

        context = super().get_context_data(**kwargs)

        context["nationality"] = models.Nationality.objects.all() 

        context["caste"] = models.Caste.objects.all() 

        context["religion"] = models.Religion.objects.all() 

        context["bloodgroup"] = models.BloodGroup.objects.all() 

        context["designation"] = models.Designation.objects.all() 

        return context

    

    def form_valid(self, form):
        staff = self.get_object()
        
        for field in ['image','aadhar_image','degree_image']:
            new_file = form.cleaned_data.get(field)
            old_file = getattr(staff, field)

            if new_file and old_file and new_file != old_file:
                old_path = os.path.join(settings.MEDIA_ROOT, str(old_file))
                if os.path.isfile(old_path):
                    os.remove(old_path)

        obj = form.save()

        obj.is_registered = True

        obj.save()

        messages.success(self.request,"Staff Updated Successfully")

        return super().form_valid(form)

    

    def form_invalid(self, form):

        response = super().form_invalid(form)

        messages.error(self.request,'Error, Please Try Again')

        return response

    

class StaffDeleteView(SuperUserRequiredMixin,DeleteView):

    model = models.Staff

    template_name = "adminapp/staff_list.html"

    success_url = reverse_lazy("adminapp:staff_list")

    

    def form_valid(self, form):
        event = self.get_object()
        for field in ['image','aadhar_image','degree_image']:
            file = getattr(event, field)
            if file:
                file_path = os.path.join(settings.MEDIA_ROOT, str(file))
                if os.path.isfile(file_path):
                    os.remove(file_path)
        messages.success(self.request,"Staff Deleted Successfully")

        return super().form_valid(form)



    def form_invalid(self, form):

        response = super().form_invalid(form)

        messages.error(self.request,'Error, Please Try Again')

        return response

    

class StaffDataTableAjaxView(SuperUserRequiredMixin,DataTableMixin,View):

    model = models.Staff

    queryset = models.Staff.objects.filter(is_registered=True).order_by('-id')

    

    def _get_actions(self, obj):

        """Get action buttons w/links."""

        return f'<a href="{obj.get_update_url()}" title="Edit" class="btn btn-primary btn-xs"><i class="fa fa-edit"></i></a> <a data-title="{obj}" title="Delete" onclick="showDeletemodal({obj.id})" data-bs-toggle="modal" class="btn btn-danger btn-xs btn-delete"><i class="fa fa-trash" style="color:white";></i></a>'

    def filter_queryset(self, qs):

        """Return the list of items for this view."""

        start_date = self.request.GET.get('start_date')

        end_date = self.request.GET.get('end_date')

        if self.search:

            return qs.filter(

                #  Q(state__icontains=self.search) |

                Q(staff_code__icontains=self.search) |

                Q(first_name__icontains=self.search) |

                Q(last_name__icontains=self.search) |

                Q(email__icontains=self.search) |

                Q(phone__icontains=self.search) |

                Q(phone2__icontains=self.search) |

                Q(father_name__icontains=self.search) |

                Q(mother_name__icontains=self.search) 

            )

        if start_date and end_date:

            start_date = parse_date(start_date)

            end_date = parse_date(end_date)

            qs = qs.filter(created_at__gte=start_date, created_at__lte=end_date)

            return qs

        return qs

    def prepare_results(self, qs,start_index):

        data = []

        for index,o in enumerate(qs):

            global_index = start_index + index + 1

            guardian = f"""{o.father_name} <br> {o.mother_name}) <br>"""

            aadhar_image_url = o.aadhar_image.url if o.aadhar_image else None

            degree_image_url = o.degree_image.url if o.degree_image else None

            data.append({

                'id': global_index,

                'staff_code': o.staff_code,

                'joiningdate': o.joiningdate if o.joiningdate else '',

                'image': o.image.url if o.image else '',

                'name': o.first_name + o.last_name, 

                'email': o.email if o.email else '',

                'phone': f"{o.phone} <br> {o.phone2}",

                'birth_date': o.birthdate.date() if o.birthdate else '',

                'guradian': guardian,

                'addhar_image': aadhar_image_url,

                'degree_image': degree_image_url,

                'actions': self._get_actions(o)

            })

        return data

    def get(self, request, *args, **kwargs):

        start = int(request.GET.get('start', 0))  

        length = int(request.GET.get('length', 10))

        queryset = self.filter_queryset(self.queryset)

        paginator = Paginator(queryset, length)

        page_number = (start // length) + 1  

        paginated_queryset = paginator.get_page(page_number)

        data = self.prepare_results(paginated_queryset,start)

        response_data = {

            'draw': int(request.GET.get('draw', 0)),  

            'recordsTotal': queryset.count(),  

            'recordsFiltered': paginator.count,

            'data': data  

        }

        return JsonResponse(response_data)



class StaffCareerDataTableAjaxView(SuperUserRequiredMixin,DataTableMixin,View):

    model = models.Staff

    queryset = models.Staff.objects.filter(is_registered=False).order_by('-id')

    

    def _get_actions(self, obj):

        """Get action buttons w/links."""

        return f'<a href="{obj.get_update_url()}" title="Edit" class="btn btn-primary btn-xs"><i class="fa fa-edit"></i></a> <a data-title="{obj}" title="Delete" onclick="showDeletemodal({obj.id})" data-bs-toggle="modal" class="btn btn-danger btn-xs btn-delete"><i class="fa fa-trash" style="color:white";></i></a>'

    def filter_queryset(self, qs):

        """Return the list of items for this view."""

        start_date = self.request.GET.get('start_date')

        end_date = self.request.GET.get('end_date')

        if self.search:

            return qs.filter(

                #  Q(state__icontains=self.search) |

                Q(first_name__icontains=self.search) |

                Q(last_name__icontains=self.search) |

                Q(email__icontains=self.search) |

                Q(phone__icontains=self.search) 

            )

        if start_date and end_date:

            start_date = parse_date(start_date)

            end_date = parse_date(end_date)

            qs = qs.filter(created_at__gte=start_date, created_at__lte=end_date)

            return qs

        return qs

    def prepare_results(self, qs,start_index):

        data = []

        for index,o in enumerate(qs):

            global_index = start_index + index + 1

            data.append({

                'id': global_index,

                'image': o.image.url if o.image else '',

                'name': o.first_name + o.last_name, 

                'email': o.email if o.email else '',

                'phone': o.phone,

                'birth_date': o.birthdate.date() if o.birthdate else '',

            })

        return data

    def get(self, request, *args, **kwargs):

        start = int(request.GET.get('start', 0))  

        length = int(request.GET.get('length', 10))

        queryset = self.filter_queryset(self.queryset)

        paginator = Paginator(queryset, length)

        page_number = (start // length) + 1  

        paginated_queryset = paginator.get_page(page_number)

        data = self.prepare_results(paginated_queryset,start)

        response_data = {

            'draw': int(request.GET.get('draw', 0)),  

            'recordsTotal': queryset.count(),  

            'recordsFiltered': paginator.count,

            'data': data  

        }

        return JsonResponse(response_data)





# ----------------------------------------------------------------- ADMISSION_ENQUIRY CRUD ----------------------------------------------------------------------------------



class AdmissionEnquiryCreateView(SuperUserRequiredMixin,CreateView):

    model = models.Student

    form_class = forms.AdmissionStudentForm

    template_name = "adminapp/admissionenquiry_add.html"

    success_url = reverse_lazy("adminapp:admissionenquiry_list")

    

    def get_context_data(self, **kwargs):

        context = super().get_context_data(**kwargs)

        context["standard"] = models.Standard.objects.all() 

        return context



    def form_valid(self, form):

        name = self.request.POST.getlist('name')

        print(f' ==> [Line 2270]: \033[38;2;117;216;207m[name]\033[0m({type(name).__name__}) = \033[38;2;35;162;96m{name}\033[0m')

        gender = self.request.POST.getlist('gender')

        print(f' ==> [Line 2271]: \033[38;2;3;181;162m[gender]\033[0m({type(gender).__name__}) = \033[38;2;125;17;83m{gender}\033[0m')

        birthdate = self.request.POST.getlist('birthdate')

        print(f' ==> [Line 2272]: \033[38;2;208;25;159m[birthdate]\033[0m({type(birthdate).__name__}) = \033[38;2;69;79;204m{birthdate}\033[0m')

        standard = self.request.POST.getlist('standard')

        print(f' ==> [Line 2273]: \033[38;2;128;5;103m[standard]\033[0m({type(standard).__name__}) = \033[38;2;155;160;66m{standard}\033[0m')

        remark = self.request.POST.getlist('remarksinline')

        print(f' ==> [Line 2279]: \033[38;2;103;92;241m[remark]\033[0m({type(remark).__name__}) = \033[38;2;43;113;7m{remark}\033[0m')

        

        for inname,ingender,inbirth,instandard,inremark in zip(name,gender,birthdate,standard,remark):

            try:

                standard_data = models.Standard.objects.get(id=instandard)

            except:

                standard_data = None

            obj = form.save()

            obj.first_name = inname

            obj.standard = standard_data

            obj.gender = ingender

            obj.birthdate = inbirth

            obj.remarks = inremark

            obj.save()

        

        messages.success(self.request,"Admission Enquiry Added Successfully")

        return super().form_valid(form)

    

    def form_invalid(self, form):

        response = super().form_invalid(form)

        messages.error(self.request,'Error, Please Try Again')

        print(form.errors)

        return response

    

class AdmissionEnquiryListView(SuperUserRequiredMixin,ListView):

    model = models.Student

    template_name = "adminapp/admissionenquiry_list.html"

    context_object_name = "admissionenquiry_data"

    

    def get_queryset(self):

        qs = super().get_queryset()

        qs = self.model.objects.filter(is_registered=True).order_by('-id')

        return qs



class AdmissionEnquiryDataTableMixin(SuperUserRequiredMixin,DataTableMixin, View):

    model = models.Student

    queryset = models.Student.objects.all().order_by('-id')

    

    def _get_actions(self, obj):

        """Get action buttons w/links."""

        return f'<a href="{obj.get_admissiondetail_url()}" title="Edit" class="btn btn-info btn-xs"><i class="fa fa-arrow-right"></i></a>  <a href="{obj.get_admissionupdate_url()}" title="Edit" class="btn btn-primary btn-xs"><i class="fa fa-edit"></i></a> <a data-title="{obj}" title="Delete" onclick="showDeletemodal({obj.id})" data-bs-toggle="modal" class="btn btn-danger btn-xs btn-delete"><i class="fa fa-trash" style="color:white";></i></a>'

    def filter_queryset(self, qs):

        """Return the list of items for this view."""

        start_date = self.request.GET.get('start_date')

        end_date = self.request.GET.get('end_date')

        if self.search:

            return qs.filter(

                #  Q(state__icontains=self.search) |

                Q(firstparent_name__icontains=self.search) |

                Q(secondparent_name__icontains=self.search) |

                Q(firstparent_relation__icontains=self.search) |

                Q(secondparent_relation__icontains=self.search) |

                Q(firstparent_email__icontains=self.search) |

                Q(firstparent_phone__icontains=self.search) |

                Q(secondparent_phone__icontains=self.search) |

                Q(remarks__icontains=self.search) |

                Q(status__icontains=self.search) 

            ) 

        if start_date and end_date:

            start_date = parse_date(start_date)

            end_date = parse_date(end_date)

            qs = qs.filter(created_at__gte=start_date, created_at__lte=end_date)

            return qs

        return qs

    def prepare_results(self, qs,start_index):

        data = [] 

        for index,o in enumerate(qs):

            global_index = start_index + index + 1

            if o.status == "open":

                status_data = f"""<span class="badge badge-primary">Open</span>"""

            elif o.status == "missed":

                status_data = f"""<span class="badge badge-danger">Missed</span>"""

            elif o.status == "closed":

                status_data = f"""<span class="badge badge-success">Registered</span>"""

            elif o.status == "partial":

                status_data = f"""<span class="badge badge-warning">Partially Closed</span>"""

                

            student_detail = []

            student_info = f"<li>{o.first_name} ({o.last_name}) - {o.standard.name if o.standard else ''}({o.birth_date.date() if o.birth_date else ''})</li>"

            student_detail.append(student_info)

            student_detail = "<br>".join(student_detail)

            data.append({

                'id': global_index,

                'date': o.enquiry_date.date() if o.enquiry_date else '',

                'guardian': f"""<li>{o.firstparent_name}({o.firstparent_relation}) </li><br> <li>{o.secondparent_name}({o.secondparent_relation})</li>""",

                'student': student_detail,

                'email': o.firstparent_email if o.firstparent_email else '',

                'phone': o.firstparent_phone if o.firstparent_phone else '' + o.secondparent_phone if o.secondparent_phone else '',

                'description': o.remarks,

                'status': status_data,

                'actions': self._get_actions(o)

            })

        return data

    def get(self, request, *args, **kwargs):

        start = int(request.GET.get('start', 0))  

        length = int(request.GET.get('length', 10))

        queryset = self.filter_queryset(self.queryset)

        paginator = Paginator(queryset, length)

        page_number = (start // length) + 1  

        paginated_queryset = paginator.get_page(page_number)

        data = self.prepare_results(paginated_queryset,start)

        response_data = {

            'draw': int(request.GET.get('draw', 0)),  

            'recordsTotal': queryset.count(),  

            'recordsFiltered': paginator.count,

            'data': data  

        }

        return JsonResponse(response_data)



class AdmissionEnquiryUpdateView(SuperUserRequiredMixin,UpdateView):

    model = models.Student

    form_class = forms.AdmissionStudentForm

    template_name = "adminapp/admissionenquiry_update.html"

    success_url = reverse_lazy("adminapp:admissionenquiry_list")

    

    def get_context_data(self, **kwargs):

        context = super().get_context_data(**kwargs)

        context["standard"] = models.Standard.objects.all() 

        return context 

    

    def form_valid(self, form):

        obj = form.save()

        messages.success(self.request,"Admission Enquiry Updated Successfully")

        return super().form_valid(form)

    

    def form_invalid(self, form):

        response = super().form_invalid(form)

        messages.error(self.request,'Error, Please Try Again')

        return response

    

class AdmissionEnquiryDeleteView(SuperUserRequiredMixin,DeleteView):

    model = models.Student

    template_name = "adminapp/admissionenquiry_list.html"

    success_url = reverse_lazy("adminapp:admissionenquiry_list")

    

    def form_valid(self, form):

        form

        messages.success(self.request,"Admission Enquiry Deleted Successfully")

        return super().form_valid(form)

    

    def form_invalid(self, form):

        response = super().form_invalid(form)

        messages.error(self.request,'Error, Please Try Again')

        return response



class AdmissionEnquiryDetailView(SuperUserRequiredMixin,DetailView):

    model = models.Student

    template_name = "adminapp/admissionenquiry_detail.html"

    context_object_name = "data"

    

    def get_context_data(self, **kwargs):

        context = super().get_context_data(**kwargs)

        # context["inline"] = models.AdmissionEnquiryInline.objects.filter(admission=self.get_object())

        context["followup"] = models.FollowUpDetails.objects.filter(student=self.get_object())

        return context

    

    def post(self, request, *args, **kwargs):

        pk = kwargs.get('pk')

        student = models.Student.objects.get(pk=pk)

        date = self.request.POST.get('date')

        next_date = self.request.POST.get('next_date')

        status = self.request.POST.get('status')

        remarks = self.request.POST.get('remarks')

        data = models.FollowUpDetails.objects.create(student=student,

                                                     date=date,

                                                     next_date=next_date,

                                                     status=status,

                                                     remarks=remarks,

                                                     )

        student.status = status
        if status == "closed":
            student.is_registered = True
            try:
                user = models.User.objects.get(username=student.firstparent_email)
                print("parent username exists")
                student.user = user
            except:
                user = models.User.objects.create_user(username=student.firstparent_email,
                                              password=str(student.firstparent_phone),
                                              is_staff=True)
                user.set_password(str(student.firstparent_phone))
                user.save()
                student.user = user
            student.register_date = datetime.datetime.now()
        else:
            student.is_registered = False
            student.user = None
            student.register_date = None

        student.save()

        messages.success(self.request,"Follow Up Added Successfully")

        return redirect("adminapp:admissionenquiry_detail",pk=pk)

    

class FollowDetailsDeleteView(SuperUserRequiredMixin,DeleteView):

    model = models.FollowUpDetails

    template_name = "adminapp/admissionenquiry_detail.html"

    

    def get_success_url(self):

        student = self.object.student

        messages.success(self.request,"Follow Up Deleted Successfully")

        latest_followup = models.FollowUpDetails.objects.filter(student=student).exclude(id=self.object.id).order_by('-created_at').first()



        if latest_followup:

            student.status = latest_followup.status
            if latest_followup.status == "open" or "missed":
                student.is_registered = False
                student.register_date = None
            else:
                student.is_registered = True
                student.register_date = datetime.datetime.now()

            student.save()

        else:

            student.status = "open"  

            student.save()



        return reverse_lazy('adminapp:admissionenquiry_detail', kwargs={'pk': student.id})

    

# ----------------------------------------------------------------- DAILY_PHOTOS CRUD ----------------------------------------------------------------------------------



class DailyPhotosDetailsCreateView(SuperUserRequiredMixin,CreateView):

    model = models.DailyPhotosDetails

    form_class = forms.DailyPhotosDetailsForm

    template_name = "adminapp/dailyphotos_add.html"

    success_url = reverse_lazy("adminapp:dailyphotos_list")

    

    def get_context_data(self, **kwargs):

        context = super().get_context_data(**kwargs)

        context["course"] = models.Course.objects.all() 

        context["standard"] = models.Standard.objects.all() 

        return context



    def form_valid(self, form):

        obj = form.save()

        document = self.request.FILES.getlist('document')

        for image in document:

            inline = models.DailyImages.objects.create(daily_photo=obj,image=image)

        messages.success(self.request,"Daily Photos Added Successfully")

        return super().form_valid(form)

    

    def form_invalid(self, form):

        response = super().form_invalid(form)

        messages.error(self.request,'Error, Please Try Again')

        return response

    

class DailyPhotosDetailsListView(SuperUserRequiredMixin,ListView):

    model = models.DailyPhotosDetails

    template_name = "adminapp/dailyphotos_list.html"

    context_object_name = "dailyphotos_data"

    

    def get_queryset(self):

        qs = super().get_queryset()

        qs = self.model.objects.order_by('-id')

        return qs

    

class DailyPhotosDetailsUpdateView(SuperUserRequiredMixin,UpdateView):

    model = models.DailyPhotosDetails

    form_class = forms.DailyPhotosDetailsForm

    template_name = "adminapp/dailyphotos_update.html"

    success_url = reverse_lazy("adminapp:dailyphotos_list")

    

    def get_context_data(self, **kwargs):

        context = super().get_context_data(**kwargs)

        context["course"] = models.Course.objects.all() 

        context["standard"] = models.Standard.objects.all() 

        return context

    

    def form_valid(self, form):

        form

        messages.success(self.request,"Daily Photos Updated Successfully")

        return super().form_valid(form)

    

    def form_invalid(self, form):

        response = super().form_invalid(form)

        messages.error(self.request,'Error, Please Try Again')

        return response

    

class DailyPhotosDetailsDeleteView(SuperUserRequiredMixin,DeleteView):

    model = models.DailyPhotosDetails

    template_name = "adminapp/dailyphotos_list.html"

    success_url = reverse_lazy("adminapp:dailyphotos_list")



    def form_valid(self, form):

        form

        messages.success(self.request,"Daily Photos Deleted Successfully")

        return super().form_valid(form)



    def form_invalid(self, form):

        response = super().form_invalid(form)

        messages.error(self.request,'Error, Please Try Again')

        return response



class DailyPhotosDetailsDataTableAjaxView(SuperUserRequiredMixin,DataTableMixin,View):

    model = models.DailyPhotosDetails

    queryset = models.DailyPhotosDetails.objects.all().order_by('-id')

    

    def _get_actions(self, obj):

        """Get action buttons w/links."""

        return f'<a href="{obj.get_update_url()}" title="Edit" class="btn btn-primary btn-xs"><i class="fa fa-edit"></i></a> <a data-title="{obj}" title="Delete" onclick="showDeletemodal({obj.id})" data-bs-toggle="modal" class="btn btn-danger btn-xs btn-delete"><i class="fa fa-trash" style="color:white";></i></a>'

    def filter_queryset(self, qs):

        """Return the list of items for this view."""

        start_date = self.request.GET.get('start_date')

        end_date = self.request.GET.get('end_date')

        if self.search:

            return qs.filter(

                #  Q(state__icontains=self.search) |

                Q(course__name__icontains=self.search) |

                Q(standard__name__icontains=self.search) |

                Q(description__icontains=self.search) 

            )

        if start_date and end_date:

            start_date = parse_date(start_date)

            end_date = parse_date(end_date)

            qs = qs.filter(created_at__gte=start_date, created_at__lte=end_date)

            return qs

        return qs

    def prepare_results(self, qs,start_index):

        data = []

        for index,o in enumerate(qs):

            global_index = start_index + index + 1

            inline_data = o.images.all()

            carousel_html = '<div id="carouselExample{}" class="carousel slide" data-bs-ride="carousel">'.format(global_index)

            carousel_html += '<div class="carousel-inner">'

            

            for idx, item in enumerate(inline_data):

                active_class = 'active' if idx == 0 else ''

                carousel_html += f'''

                    <div class="carousel-item {active_class}">

                        <img src="{item.image.url if item.image else None}" class="d-block w-100" height="100px" alt="Image {idx + 1}">

                    </div>

                '''

            

            carousel_html += '</div>'

            carousel_html += '''

                <a class="carousel-control-prev" href="#carouselExample{0}" role="button" data-bs-slide="prev">

                    <span class="carousel-control-prev-icon" aria-hidden="true"></span>

                    <span class="visually-hidden">Previous</span>

                </a>

                <a class="carousel-control-next" href="#carouselExample{0}" role="button" data-bs-slide="next">

                    <span class="carousel-control-next-icon" aria-hidden="true"></span>

                    <span class="visually-hidden">Next</span>

                </a>

            </div>'''.format(global_index)

            data.append({

                'id': global_index,

                'date': o.date.date() if o.date else '',

                'course': o.course.name if o.course else '',

                'standard': o.standard.name if o.standard else '',

                'images': carousel_html, 

                'description': o.description,

                'actions': self._get_actions(o)

            })

        return data

    def get(self, request, *args, **kwargs):

        start = int(request.GET.get('start', 0))  

        length = int(request.GET.get('length', 10))

        queryset = self.filter_queryset(self.queryset)

        paginator = Paginator(queryset, length)

        page_number = (start // length) + 1  

        paginated_queryset = paginator.get_page(page_number)

        data = self.prepare_results(paginated_queryset,start)

        response_data = {

            'draw': int(request.GET.get('draw', 0)),  

            'recordsTotal': queryset.count(),  

            'recordsFiltered': paginator.count,

            'data': data  

        }

        return JsonResponse(response_data)

    

# ----------------------------------------------------------------- TIMETABLE CRUD ----------------------------------------------------------------------------------



class TimeTableCreateView(SuperUserRequiredMixin,CreateView):

    model = models.WeeklyTimeTable

    form_class = forms.WeeklyTimeTableForm

    template_name = "adminapp/timetable_add.html"

    success_url = reverse_lazy("adminapp:timetable_list")

    

    def get_context_data(self, **kwargs):

        context = super().get_context_data(**kwargs)

        context["course"] = models.Course.objects.all() 

        context["standard"] = models.Standard.objects.all() 

        return context



    def form_valid(self, form):

        obj = form.save()

        # session = self.request.POST.getlist('session')

        # course = self.request.POST.getlist('course')

        # start_time = self.request.POST.getlist('start_time')

        # end_time = self.request.POST.getlist('end_time')

        # for insession,incourse,instart,inend in zip(session,course,start_time,end_time):

        #     course_obj = models.Course.objects.get(id=incourse)

        #     inline = models.TimeTableInline.objects.create(timetable=obj,session=insession,start_time=instart,end_time=inend,course=course_obj)

        messages.success(self.request,"TimeTable Added Successfully")

        return super().form_valid(form)

    

    def form_invalid(self, form):

        response = super().form_invalid(form)

        messages.error(self.request,'Error, Please Try Again')

        return response

    

class TimeTableListView(SuperUserRequiredMixin,ListView):

    model = models.WeeklyTimeTable

    template_name = "adminapp/timetable_list.html"

    context_object_name = "timetable_data"

    

    def get_queryset(self):

        qs = super().get_queryset()

        qs = self.model.objects.order_by('-id')

        return qs

    

class TimeTableUpdateView(SuperUserRequiredMixin,UpdateView):

    model = models.WeeklyTimeTable

    form_class = forms.WeeklyTimeTableForm

    template_name = "adminapp/timetable_update.html"

    success_url = reverse_lazy("adminapp:timetable_list")

    

    def get_context_data(self, **kwargs):

        context = super().get_context_data(**kwargs)

        context["course"] = models.Course.objects.all() 

        context["standard"] = models.Standard.objects.all() 

        # context["inline"] = models.TimeTableInline.objects.filter(timetable=self.get_object()) 

        return context

    

    def form_valid(self, form):
        staff = self.get_object()
        for field in ['image']:
            new_file = form.cleaned_data.get(field)
            old_file = getattr(staff, field)
            if new_file and old_file and new_file != old_file:
                old_path = os.path.join(settings.MEDIA_ROOT, str(old_file))
                if os.path.isfile(old_path):
                    os.remove(old_path)


        obj = form.save()

        # session = self.request.POST.getlist('session')

        # course = self.request.POST.getlist('course')

        # start_time = self.request.POST.getlist('start_time')

        # end_time = self.request.POST.getlist('end_time')

        # models.TimeTableInline.objects.filter(timetable=self.get_object()).delete()

        # for insession,incourse,instart,inend in zip(session,course,start_time,end_time):

        #     course_obj = models.Course.objects.get(id=incourse)

        #     inline = models.TimeTableInline.objects.create(timetable=obj,session=insession,start_time=instart,end_time=inend,course=course_obj)

        messages.success(self.request,"TimeTable Updated Successfully")

        return super().form_valid(form)

    

    def form_invalid(self, form):

        response = super().form_invalid(form)

        messages.error(self.request,'Error, Please Try Again')

        return response

    

class TimeTableDeleteView(SuperUserRequiredMixin,DeleteView):

    model = models.WeeklyTimeTable

    template_name = "adminapp/timetable_list.html"

    success_url = reverse_lazy("adminapp:timetable_list")



    def form_valid(self, form):

        event = self.get_object()
        for field in ['image']:
            file = getattr(event, field)
            if file:
                file_path = os.path.join(settings.MEDIA_ROOT, str(file))
                if os.path.isfile(file_path):
                    os.remove(file_path)

        messages.success(self.request,"TimeTable Deleted Successfully")

        return super().form_valid(form)

    

    def form_invalid(self, form):

        response = super().form_invalid(form)

        messages.error(self.request,'Error, Please Try Again')

        return response



class TimeTableDataTableAjaxView(SuperUserRequiredMixin,DataTableMixin,View):

    model = models.WeeklyTimeTable

    queryset = models.WeeklyTimeTable.objects.all().order_by('-id')

    

    def _get_actions(self, obj):

        """Get action buttons w/links."""

        return f'<a href="{obj.get_update_url()}" title="Edit" class="btn btn-primary btn-xs"><i class="fa fa-edit"></i></a> <a data-title="{obj}" title="Delete" onclick="showDeletemodal({obj.id})" data-bs-toggle="modal" class="btn btn-danger btn-xs btn-delete"><i class="fa fa-trash" style="color:white";></i></a>'

    def filter_queryset(self, qs):

        """Return the list of items for this view."""

        start_date = self.request.GET.get('start_date')

        end_date = self.request.GET.get('end_date')

        if self.search:

            return qs.filter(

                #  Q(state__icontains=self.search) |

                Q(standard__name__icontains=self.search) |

                Q(description__icontains=self.search) 

            )

        if start_date and end_date:

            start_date = parse_date(start_date)

            end_date = parse_date(end_date)

            qs = qs.filter(created_at__gte=start_date, created_at__lte=end_date)

            return qs

        return qs

    def prepare_results(self, qs,start_index):

        data = []

        for index,o in enumerate(qs):

            global_index = start_index + index + 1

            inline_data = o.timetables.all()

            inline_details = " ".join([f"{idx+1} - {item.course.name if item.course else ''}({item.start_time if item.start_time else ''}:{item.end_time if item.end_time else ''}) <br>" for idx,item in enumerate(inline_data)])

            

            data.append({

                'id': global_index,

                'date': o.date.date() if o.date else '',

                'day': o.date.strftime('%A') if o.date else '', 

                'standard': o.standard.name if o.standard else '',

                'sessions': inline_details,

                'description': o.description,

                'actions': self._get_actions(o)

            })

        return data

    def get(self, request, *args, **kwargs):

        start = int(request.GET.get('start', 0))  

        length = int(request.GET.get('length', 10))

        queryset = self.filter_queryset(self.queryset)

        paginator = Paginator(queryset, length)

        page_number = (start // length) + 1  

        paginated_queryset = paginator.get_page(page_number)

        data = self.prepare_results(paginated_queryset,start)

        response_data = {

            'draw': int(request.GET.get('draw', 0)),  

            'recordsTotal': queryset.count(),  

            'recordsFiltered': paginator.count,

            'data': data  

        }

        return JsonResponse(response_data)

    

    

# ----------------------------------------------------------------- STUDENT CRUD ----------------------------------------------------------------------------------



class StudentCreateView(SuperUserRequiredMixin,CreateView):

    model = models.Student

    form_class = forms.StudentForm

    template_name = "adminapp/student_add.html"

    success_url = reverse_lazy("adminapp:student_list")

    

    def get_context_data(self, **kwargs):

        current_year = datetime.datetime.now().year

        if datetime.datetime.now().month >= 4:

            prev = f"{current_year}/{str(current_year + 1)[2:]}"

        else:

            prev = f"{current_year - 1}/{str(current_year)[2:]}"

        try:

            student = models.Student.objects.all().order_by('-id').first()

            admission_parts = student.admission_id.split("/")  

        

            last_part = int(admission_parts[-1])  

            new_last_part = last_part + 1  

            admission_id = f"{prev}/{new_last_part}"

        except:

            student = None

            new_id = 1

            admission_id = f"{prev}/{new_id}"

            

        context = super().get_context_data(**kwargs)

        context["course"] = models.Course.objects.all() 

        context["standard"] = models.Standard.objects.all() 

        context["nationality"] = models.Nationality.objects.all() 

        context["religion"] = models.Religion.objects.all() 

        context["caste"] = models.Caste.objects.all() 

        context["bloodgroup"] = models.BloodGroup.objects.all() 

        context["house"] = models.StudentHouse.objects.all() 

        context["student"] = models.Student.objects.all() 

        context["admission_id"] = admission_id

        return context



    def form_valid(self, form):

        obj = form.save(commit=False)
        username = self.request.POST.get('firstparent_email')
        password = self.request.POST.get('firstparent_phone')
        try:
            user = models.User.objects.get(username=username)
            messages.error(self.request,"Error, This Email Already Exists")
            return redirect("adminapp:student_add")
        except:
            user = models.User.objects.create_user(username=username,password=password,is_staff=True)
        obj.user = user
        obj.is_registered = True
        obj.save()

        health_issue = self.request.POST.getlist('health_issue')

        for inhealth in health_issue:

            inline = models.Studentinline.objects.create(student=obj,health_issue=inhealth)

        messages.success(self.request,"Student Added Successfully")

        return super().form_valid(form)

    

    def form_invalid(self, form):

        response = super().form_invalid(form)

        messages.error(self.request,'Error, Please Try Again')

        return response

    

class StudentListView(SuperUserRequiredMixin,ListView):

    model = models.Student

    template_name = "adminapp/student_list.html"

    context_object_name = "student_data"

    

    def get_context_data(self, **kwargs):

        context = super().get_context_data(**kwargs)

        context["standard"] = models.Standard.objects.all()

        return context

    

    def get_queryset(self):

        qs = super().get_queryset()

        qs = self.model.objects.order_by('-id')

        print(qs)

        return qs

    

class StudentRegisteredListView(SuperUserRequiredMixin,ListView):

    model = models.Student

    template_name = "adminapp/studentregistered_list.html"

    context_object_name = "studentregistered_data"

    

    def get_queryset(self):

        qs = super().get_queryset()

        qs = self.model.objects.filter(is_registered=True).order_by('-id')

        return qs

    

class StudentUpdateView(SuperUserRequiredMixin,UpdateView):

    model = models.Student

    form_class = forms.StudentForm

    template_name = "adminapp/student_update.html"

    success_url = reverse_lazy("adminapp:student_list")

    

    def get_context_data(self, **kwargs):

        context = super().get_context_data(**kwargs)

        context["course"] = models.Course.objects.all() 

        context["standard"] = models.Standard.objects.all() 

        context["nationality"] = models.Nationality.objects.all() 

        context["religion"] = models.Religion.objects.all() 

        context["caste"] = models.Caste.objects.all() 

        context["bloodgroup"] = models.BloodGroup.objects.all() 

        context["house"] = models.StudentHouse.objects.all() 

        context["student"] = models.Student.objects.all()

        context["inline"] = models.Studentinline.objects.filter(student=self.get_object()) 

        return context

    

    def form_valid(self, form):
        student = self.get_object()

        for field in ['image', 'aadhar_image', 'birth_certificate']:
            new_file = form.cleaned_data.get(field)
            old_file = getattr(student, field)

            if new_file and old_file and new_file != old_file:
                old_path = os.path.join(settings.MEDIA_ROOT, str(old_file))
                if os.path.isfile(old_path):
                    os.remove(old_path)

        student = form.save(commit=False)
        student.user = self.request.user
        student.is_registered = True
        student.save()

        models.Studentinline.objects.filter(student=student).delete()
        health_issues = self.request.POST.getlist('health_issue')
        for issue in health_issues:
            if issue.strip():
                models.Studentinline.objects.create(student=student, health_issue=issue)

        messages.success(self.request, "Student Updated Successfully")
        return super().form_valid(form)

    

    def form_invalid(self, form):

        response = super().form_invalid(form)
        print(form.errors)

        messages.error(self.request,'Error, Please Try Again')

        return response

    

class StudentDeleteView(SuperUserRequiredMixin,DeleteView):

    model = models.Student

    template_name = "adminapp/student_list.html"

    success_url = reverse_lazy("adminapp:student_list")

    

    def form_valid(self, form):

        student = self.get_object()
        
        for field in ['image', 'aadhar_image', 'birth_certificate']:
            file = getattr(student, field)
            if file:
                file_path = os.path.join(settings.MEDIA_ROOT, str(file))
                if os.path.isfile(file_path):
                    os.remove(file_path)

        messages.success(self.request,"Student Deleted Successfully")

        return super().form_valid(form)

    

    def form_invalid(self, form):

        response = super().form_invalid(form)
        messages.error(self.request,'Error, Please Try Again')

        return response

    

class StudentDataTableAjaxView(SuperUserRequiredMixin,DataTableMixin,View):

    model = models.Student

    queryset = models.Student.objects.filter(is_registered=True).order_by('-id')

    

    def _get_actions(self, obj):

        """Get action buttons w/links."""
        
        return f'<button type="button"  data-student-id="{obj.id}" title="Edit" class="btn btn-secondary btn-xs generatePdfBtn"><i class="fa fa-arrow-down"></i></button>   <a href="{obj.get_update_url()}" title="Edit" class="btn btn-primary btn-xs"><i class="fa fa-edit"></i></a> <a data-title="{obj}" title="Delete" onclick="showDeletemodal({obj.id})" data-bs-toggle="modal" class="btn btn-danger btn-xs btn-delete"><i class="fa fa-trash" style="color:white";></i></a>'


    def filter_queryset(self, qs):

        """Return the list of items for this view."""

        start_date = self.request.GET.get('start_date')

        end_date = self.request.GET.get('end_date')

        name = self.request.GET.get('search_name', '').strip()

        print(f' ==> [Line 2899]: \033[38;2;152;205;17m[name]\033[0m({type(name).__name__}) = \033[38;2;98;104;173m{name}\033[0m')

        standard = self.request.GET.get('search_standard', '').strip()

        print(f' ==> [Line 2901]: \033[38;2;40;184;63m[standard]\033[0m({type(standard).__name__}) = \033[38;2;25;32;226m{standard}\033[0m')

        

        if name:

            qs = qs.filter(

                Q(first_name__icontains=name) |

                Q(last_name__icontains=name) |

                Q(firstparent_name__icontains=name) |

                Q(secondparent_name__icontains=name)

            )

        

        if standard:

            qs = qs.filter(standard__id=standard)

            

        if self.search:

            return qs.filter(

                #  Q(state__icontains=self.search) |

                Q(first_name__icontains=self.search) |

                Q(last_name__icontains=self.search) |

                Q(gender__icontains=self.search) |

                Q(firstparent_name__icontains=self.search) |

                Q(secondparent_name__icontains=self.search) |

                Q(standard__name__icontains=self.search) |

                Q(remarks__icontains=self.search) 

            )

        if start_date and end_date:

            start_date = parse_date(start_date)

            end_date = parse_date(end_date)

            qs = qs.filter(created_at__gte=start_date, created_at__lte=end_date)

            return qs

        return qs

    def prepare_results(self, qs,start_index):

        data = []

        for index,o in enumerate(qs):

            global_index = start_index + index + 1

            guardian = f"""{o.firstparent_name}({o.firstparent_relation}) : {o.firstparent_occupation} : {o.firstparent_phone} <br>

                        {o.secondparent_name}({o.secondparent_relation}) : {o.secondparent_occupation} : {o.secondparent_phone} <br>"""
            first_name = o.first_name or ''
            last_name = o.last_name or ''
            new_tag = ' (New Student)' if o.is_new_student else '(Old Student)'
            try:
                image_url = self.resolve_existing_url_case(o.image.url) if o.image else ''
            except Exception as e:
                print("Error resolving image:", e)
                image_url = (o.image.url) if o.image else ''

            try:
                aadhar_url = self.resolve_existing_url_case(o.aadhar_image.url) if o.aadhar_image else ''
            except Exception as e:
                print("Error resolving aadhar image:", e)
                aadhar_url = (o.aadhar_image.url) if o.aadhar_image else ''

            try:
                birth_cert_url = self.resolve_existing_url_case(o.birth_certificate.url) if o.birth_certificate else ''
            except Exception as e:
                print("Error resolving birth cert:", e)
                birth_cert_url = (o.birth_certificate.url) if o.birth_certificate else ''

            data.append({

                'id': global_index,

                'image': image_url,
                # 'image': o.image.url if o.image else '',
                
                'name': f"{first_name} {last_name}{new_tag}",

                'standard': o.standard.name if o.standard else '',

                'gender': o.gender,

                'birth_date': o.birth_date.date() if o.birth_date else '',

                'guradian': guardian,

                'addhar_image': aadhar_url,
                # 'addhar_image': o.aadhar_image.url if o.aadhar_image else '',

                'birth_certificate': birth_cert_url,
                # 'birth_certificate': o.birth_certificate.url if o.birth_certificate else '',

                'remarks': o.remarks,

                'actions': self._get_actions(o)

            })

        print(f' ==> [Line 5980]: \033[38;2;158;21;94m[data]\033[0m({type(data).__name__}) = \033[38;2;191;37;97m{data}\033[0m')
        return data

    def get(self, request, *args, **kwargs):

        start = int(request.GET.get('start', 0))  

        length = int(request.GET.get('length', 10))

        queryset = self.filter_queryset(self.queryset)

        paginator = Paginator(queryset, length)

        page_number = (start // length) + 1  

        paginated_queryset = paginator.get_page(page_number)

        data = self.prepare_results(paginated_queryset,start)

        response_data = {

            'draw': int(request.GET.get('draw', 0)),  

            'recordsTotal': queryset.count(),  

            'recordsFiltered': paginator.count,

            'data': data  

        }

        return JsonResponse(response_data)


class StudentDetailDownload(SuperUserRequiredMixin,DetailView):
    model = models.Student
    template_name = 'adminapp/student_list.html'
    
    def post(self,request,*args,**kwargs):
        print("ehiiiiiiiiii................")
        student = self.get_object()
        context = {
            'student':student,
        }
        return render(request,'adminapp/student_detail.html',context)

    

# ----------------------------------------------------------------- MESSAGES CRUD ----------------------------------------------------------------------------------



class MessagesCreateView(SuperUserRequiredMixin,CreateView):

    model = models.Messages

    form_class = forms.MessagesForm

    template_name = "adminapp/messages_add.html"

    success_url = reverse_lazy("adminapp:messages_list")

    

    def get_context_data(self, **kwargs):

        context = super().get_context_data(**kwargs)

        context["users"] = models.User.objects.all() 

        return context



    def form_valid(self, form):

        form

        messages.success(self.request,"Message Sent Successfully")

        return super().form_valid(form)

    

    def form_invalid(self, form):

        response = super().form_invalid(form)

        messages.error(self.request,'Error, Please Try Again')

        return response

class MessagesListView(SuperUserRequiredMixin,ListView):
    model = models.Messages
    template_name = "adminapp/messages_list.html"
    context_object_name = "messages_data"
    
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        standard_id = self.request.GET.get('standard')
        search_query = self.request.GET.get('search', '')

        students = models.Student.objects.filter(is_registered=True)
        if standard_id:
            students = students.filter(standard__id=standard_id)

        if search_query:
            students = students.filter(
                Q(first_name__icontains=search_query) |
                Q(last_name__icontains=search_query) |
                Q(firstparent_email__icontains=search_query)
            )
            
        print(f' ==> [Line 3039]: \033[38;2;121;162;27m[students]\033[0m({type(students).__name__}) = \033[38;2;166;52;234m{students}\033[0m')
        student_message_data = []
        for student in students:
            try:
                parent_user = models.User.objects.get(username=student.firstparent_email)
            except:
                parent_user = None
            if parent_user:
                messages = models.Messages.objects.filter(
                    Q(to_user=parent_user) | Q(from_user=parent_user) 
                ).order_by('created_at') 
            else:
                messages = models.Messages.objects.none()
            unread_count = messages.filter(to_user=self.request.user,is_seen=False).count()
            last_message = messages.last() if messages else None
            student_data = {
                'student_name': student.first_name if student.first_name else '' + " " + student.last_name if student.last_name else '',
                'parent_name': student.firstparent_email,  
                'messages': messages,
                'unread_count': unread_count,
                'last_message': last_message,
                'student_id': student.id
            }
            student_message_data.append(student_data)

        context["standard"] = models.Standard.objects.all()  
        context["student_message_data"] = student_message_data  
        context["search_query"] = search_query
        context["standard_id"] = standard_id
        return context
        
    def get_queryset(self):
        qs = super().get_queryset()
        qs = self.model.objects.order_by('-id')
        return qs 
    
    def post(self,request):
        message = self.request.POST.get('message')
        from_user = self.request.user
        to_user_id = self.request.POST.get('to_user')
        try:
            to_student = models.Student.objects.get(id=to_user_id)
            if not to_student.user:
                return JsonResponse({
                    "status": "error",
                    "error": "No user associated with the selected student."
                }, status=400)
            # Create the message
            to_user = to_student.user
            message_sent = models.Messages.objects.create(
                from_user=from_user,
                to_user=to_user,
                message=message
            )

            # Return JSON response
            return JsonResponse({
                "status": "success",
                "message": message_sent.message,
                "from_user":from_user.username,
                "created_at": message_sent.created_at.strftime("%d/%m, %I:%M %p"),
                
            })

        except Exception as e:
            return JsonResponse({"status": f"error {e}", "error": str(e)}, status=400)


def mark_seen(request,pk):

    student = models.Student.objects.get(id=pk)

    user = models.User.objects.get(username=student.user.username)

    parent_user = models.User.objects.filter(username=student.firstparent_email).first()



    if parent_user:

        models.Messages.objects.filter(

            (Q(to_user=parent_user) | Q(from_user=parent_user)),

            is_seen=False

        ).update(is_seen=True)

        return JsonResponse({'status': 'success'}, status=200)

    else:

        return JsonResponse({'status': 'parent_user_not_found'}, status=404)

    

class MessagesUpdateView(SuperUserRequiredMixin,UpdateView):

    model = models.Messages

    form_class = forms.MessagesForm

    template_name = "adminapp/messages_update.html"

    success_url = reverse_lazy("adminapp:messages_list")

    

    def get_context_data(self, **kwargs):

        context = super().get_context_data(**kwargs)

        context["users"] = models.User.objects.all() 

        return context

    

    def form_valid(self, form):

        form

        return super().form_valid(form)

    

    def form_invalid(self, form):

        response = super().form_invalid(form)

        return response

    

class MessagesDeleteView(SuperUserRequiredMixin,DeleteView):

    model = models.Messages

    template_name = "adminapp/messages_list.html"

    success_url = reverse_lazy("adminapp:messages_list")

   

class MessagesDetailView(SuperUserRequiredMixin,DetailView):

    model = models.User

    template_name = "adminapp/messages_detail.html"

    context_object_name = "user_data"

    

    def get_context_data(self, **kwargs):

        context = super().get_context_data(**kwargs)

        qs = models.Messages.objects.filter(Q(from_user=self.get_object()) | Q(to_user=self.get_object())).order_by('created_at')

        

        messages_seen = qs.filter(to_user=self.request.user, is_seen=False)

        messages_seen.update(is_seen=True) 



        context["messages_received"] = models.Messages.objects.filter(to_user=self.request.user,from_user=self.get_object())

        context["messages_data"] =  models.Messages.objects.filter(Q(from_user=self.get_object()) | Q(to_user=self.get_object())).order_by('created_at')

        return context

    

    def post(self,request,*args,**kwargs):

        message = self.request.POST.get('message')

        from_user = self.request.POST.get('from_user')

        to_user = self.request.POST.get('to_user')

        from_data = models.User.objects.get(username=from_user)

        to_data = models.User.objects.get(username=to_user)

        message_sent = models.Messages.objects.create(from_user=from_data,to_user=to_data,message=message)

        if message_sent:

            messages.success(self.request,"Message Sent Successfully")

        else:

            messages.error(self.request,'Error, Please Try Again')

        return redirect("adminapp:messages_detail",pk=self.get_object().id)

    

# ----------------------------------------------------------------- STUDENT_LEAVE_REQUEST CRUD ----------------------------------------------------------------------------------



class StudentLeaveRequestCreateView(SuperUserRequiredMixin,CreateView):

    model = models.StudentLeaveRequest

    form_class = forms.StudentLeaveRequestForm

    template_name = "adminapp/studentleaverequest_add.html"

    success_url = reverse_lazy("adminapp:studentleaverequest_list")

    

    def get_context_data(self, **kwargs):

        context = super().get_context_data(**kwargs)

        context["student"] = models.Student.objects.all() 

        return context



    def form_valid(self, form):

        obj = form.save(commit=False)

        obj.user = self.request.user

        obj.save()

        messages.success(self.request,"Student Leave Request Added Successfully")

        return super().form_valid(form)

    

    def form_invalid(self, form):

        response = super().form_invalid(form)

        messages.error(self.request,'Error, Please Try Again')

        return response

    

class StudentLeaveRequestListView(SuperUserRequiredMixin,ListView):

    model = models.StudentLeaveRequest

    template_name = "adminapp/studentleaverequest_list.html"

    context_object_name = "studentleaverequest_data"

    

    def get_queryset(self):

        qs = super().get_queryset()

        qs = self.model.objects.order_by('-id')

        return qs

    

class StudentLeaveRequestUpdateView(SuperUserRequiredMixin,UpdateView):

    model = models.StudentLeaveRequest

    form_class = forms.StudentLeaveRequestForm

    template_name = "adminapp/studentleaverequest_update.html"

    success_url = reverse_lazy("adminapp:studentleaverequest_list")

    

    def get_context_data(self, **kwargs):

        context = super().get_context_data(**kwargs)

        context["student"] = models.Student.objects.all() 

        return context

    

    def form_valid(self, form):

        form

        messages.success(self.request,"Student Leave Request Updated Successfully")

        return super().form_valid(form)

    

    def form_invalid(self, form):

        response = super().form_invalid(form)

        messages.error(self.request,'Error, Please Try Again')

        return response

    

class StudentLeaveRequestDeleteView(SuperUserRequiredMixin,DeleteView):

    model = models.StudentLeaveRequest

    template_name = "adminapp/studentleaverequest_list.html"

    success_url = reverse_lazy("adminapp:studentleaverequest_list")

    

    def form_invalid(self, form):

        response = super().form_invalid(form)

        messages.error(self.request,'Error, Please Try Again')

        return response



    def form_valid(self, form):

        form

        messages.success(self.request,"Student Leave Request Deleted Successfully")

        return super().form_valid(form)

    

class StudentLeaveRequestDetailView(SuperUserRequiredMixin,DetailView):

    model = models.StudentLeaveRequest

    template_name = "adminapp/studentleaverequest_detail.html"

    context_object_name = "data"

    

    def post(self,request,*args,**kwargs):

        status = self.request.POST.get('status')

        feedback = self.request.POST.get('feedback')

        data = self.get_object()

        data.status = status

        data.feedback = feedback

        data.save()

        messages.success(self.request,"Student Leave Request Updated Successfully")

        return redirect("adminapp:studentleaverequest_detail",pk=data.pk)

   

class StudentLeaveRequestDataTableAjaxView(SuperUserRequiredMixin,DataTableMixin,View):

    model = models.StudentLeaveRequest

    queryset = models.StudentLeaveRequest.objects.all().order_by('-id')

    

    def _get_actions(self, obj):

        """Get action buttons w/links."""

        return f'<a href="{obj.get_detail_url()}" title="Edit" class="btn btn-info btn-xs"><i class="fa fa-arrow-right"></i></a>  <a href="{obj.get_update_url()}" title="Edit" class="btn btn-primary btn-xs"><i class="fa fa-edit"></i></a> <a data-title="{obj}" title="Delete" onclick="showDeletemodal({obj.id})" data-bs-toggle="modal" class="btn btn-danger btn-xs btn-delete"><i class="fa fa-trash" style="color:white";></i></a>'

    def filter_queryset(self, qs):

        """Return the list of items for this view."""

        start_date = self.request.GET.get('start_date')

        end_date = self.request.GET.get('end_date')

        if self.search:

            return qs.filter(

                #  Q(state__icontains=self.search) |

                Q(student__first_name__icontains=self.search) |

                Q(student__last_name__icontains=self.search) |

                Q(reason__icontains=self.search) 

            )

        if start_date and end_date:

            start_date = parse_date(start_date)

            end_date = parse_date(end_date)

            qs = qs.filter(created_at__gte=start_date, created_at__lte=end_date)

            return qs

        return qs

    def prepare_results(self, qs,start_index):

        data = []

        for index,o in enumerate(qs):

            global_index = start_index + index + 1

            if o.from_date and o.to_date:

                delta = o.to_date - o.from_date  # this will return a timedelta object

                days = delta.days  # Get the number of days as an integer

            else:

                days = 0

                

            if o.status == "pending":

                status_data = """<span class="badge badge-primary">Pending</span>"""

            elif o.status == "approved":

                status_data = """<span class="badge badge-success">Approved</span>"""

            elif o.status == "rejected":

                status_data = """<span class="badge badge-danger">Rejected</span>"""

            else:

                status_data = """<span class="badge badge-secondary">Unknown</span>"""

            data.append({

                'id': global_index,

                'name': o.student.first_name + " " + o.student.last_name,

                'date': f"{o.from_date.date() if o.from_date else ''} : {o.to_date.date() if o.to_date else ''}",

                'days': days,

                'status': status_data,

                'reason': o.reason,

                'actions': self._get_actions(o)

            })

        return data

    def get(self, request, *args, **kwargs):

        start = int(request.GET.get('start', 0))  

        length = int(request.GET.get('length', 10))

        queryset = self.filter_queryset(self.queryset)

        paginator = Paginator(queryset, length)

        page_number = (start // length) + 1  

        paginated_queryset = paginator.get_page(page_number)

        data = self.prepare_results(paginated_queryset,start)

        response_data = {

            'draw': int(request.GET.get('draw', 0)),  

            'recordsTotal': queryset.count(),  

            'recordsFiltered': paginator.count,

            'data': data  

        }

        return JsonResponse(response_data)



     

# ----------------------------------------------------------------- SYLLABUS CRUD ----------------------------------------------------------------------------------



class SyllabusCreateView(SuperUserRequiredMixin,CreateView):

    model = models.Syllabus

    form_class = forms.SyllabusForm

    template_name = "adminapp/syllabus_add.html"

    success_url = reverse_lazy("adminapp:syllabus_list")

    

    def get_context_data(self, **kwargs):

        context = super().get_context_data(**kwargs)

        context["standard"] = models.Standard.objects.all() 

        context["course"] = models.Course.objects.all() 

        return context



    def form_valid(self, form):

        obj = form.save()

        date = self.request.POST.get('date')

        desc = self.request.POST.get('description')

        month = self.request.POST.getlist('month') 

        course = self.request.POST.getlist('course') 

        topic = self.request.POST.getlist('topic')

        description = self.request.POST.getlist('inlinedescription')

        for inmonth,incourse,intopic,indescription in zip(month,course,topic,description):

            course_data = models.Course.objects.get(id=incourse) 

            inline = models.SyllabusInline.objects.create(syllabus=obj,

                                                          course=course_data,

                                                          month=inmonth,

                                                          topic=intopic,

                                                          description=indescription,

                                                          )

        messages.success(self.request,"Syllabus Added Successfully")

        return super().form_valid(form)

    

    def form_invalid(self, form):

        response = super().form_invalid(form)

        messages.error(self.request,'Error, Please Try Again')

        return response

    

from django.db.models import Count

class SyllabusListView(SuperUserRequiredMixin,ListView):

    model = models.Syllabus

    template_name = "adminapp/syllabus_list.html"

    context_object_name = "syllabus_data"

    

    def get_context_data(self, **kwargs):

        context = super().get_context_data(**kwargs)

        syllabi = models.Syllabus.objects.all() 

        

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

        context["syllabus_data"] = syllabus_data

        

        return context

    

class SyllabusUpdateView(SuperUserRequiredMixin,UpdateView):

    model = models.Syllabus

    form_class = forms.SyllabusForm

    template_name = "adminapp/syllabus_update.html"

    success_url = reverse_lazy("adminapp:syllabus_list")

    

    def get_context_data(self, **kwargs):

        context = super().get_context_data(**kwargs)

        context["users"] = models.User.objects.all() 

        context["standard"] = models.Standard.objects.all() 

        context["course"] = models.Course.objects.all() 

        context["inline"] = models.SyllabusInline.objects.filter(syllabus=self.get_object()) 

        return context

    

    def form_valid(self, form):

        obj = form.save()

        month = self.request.POST.getlist('month')

        course = self.request.POST.getlist('course')

        topic = self.request.POST.getlist('topic')

        description = self.request.POST.getlist('inlinedescription')

        models.SyllabusInline.objects.filter(syllabus=self.get_object()).delete()

        for inmonth,incourse,intopic,indescription in zip(month,course,topic,description):

            course_data = models.Course.objects.get(id=incourse)

            inline = models.SyllabusInline.objects.create(syllabus=obj,

                                                          course=course_data,

                                                          month=inmonth,

                                                          topic=intopic,

                                                          description=indescription,

                                                          )

        messages.success(self.request,"Syllabus Updated Successfully")

        return super().form_valid(form)

    

    def form_invalid(self, form):

        response = super().form_invalid(form)

        messages.error(self.request,'Error, Please Try Again')

        return response

    

class SyllabusDeleteView(SuperUserRequiredMixin,DeleteView):

    model = models.Syllabus

    template_name = "adminapp/syllabus_list.html"

    success_url = reverse_lazy("adminapp:syllabus_list")

    

    def form_valid(self, form):

        form

        messages.success(self.request,"Syllabus Deleted Successfully")

        return super().form_valid(form)

    

    def form_invalid(self, form):

        response = super().form_invalid(form)

        messages.error(self.request,'Error, Please Try Again')

        return response

    

class SyllabusDetailView(SuperUserRequiredMixin,DetailView):

    model = models.Syllabus

    template_name = "adminapp/syllabus_detail.html"

    context_object_name = 'syllabus'

    

    

    def get_context_data(self, **kwargs):

        context = super().get_context_data(**kwargs)

        syllabus = context['syllabus']

        

        # Get related syllabus inlines (month, topic, description)

        syllabus_inlines = models.SyllabusInline.objects.filter(syllabus=self.get_object())



        context['syllabus_inlines'] = syllabus_inlines

        return context



class SyllabusDataTableAjaxView(SuperUserRequiredMixin,DataTableMixin,View):

    model = models.Syllabus

    queryset = models.Syllabus.objects.all().order_by('-id')

    

    def _get_actions(self, obj):

        """Get action buttons w/links."""

        return f'<a href="{obj.get_update_url()}" title="Edit" class="btn btn-primary btn-xs"><i class="fa fa-edit"></i></a> <a data-title="{obj}" title="Delete" onclick="showDeletemodal({obj.id})" data-bs-toggle="modal" class="btn btn-danger btn-xs btn-delete"><i class="fa fa-trash" style="color:white";></i></a>'

    def filter_queryset(self, qs):

        """Return the list of items for this view."""

        start_date = self.request.GET.get('start_date')

        end_date = self.request.GET.get('end_date')

        if self.search:

            return qs.filter(

                #  Q(state__icontains=self.search) |

                Q(standard__name__icontains=self.search) |

                Q(description__icontains=self.search) 

            )

        if start_date and end_date:

            start_date = parse_date(start_date)

            end_date = parse_date(end_date)

            qs = qs.filter(created_at__gte=start_date, created_at__lte=end_date)

            return qs

        return qs

    def prepare_results(self, qs,start_index):

        data = []

        for index,o in enumerate(qs):

            global_index = start_index + index + 1

            syllabus_inlines = o.syllabus_inline.all()

            syllabus_info = []

            for inline in syllabus_inlines:

                syllabus_info.append({

                    'syllabus': f"<li>{inline.syllabus.standard.name if inline.syllabus.standard else ''} : {inline.syllabus.date.date() if inline.syllabus.date else ''}</li>",

                    'inline_data': f"<li>Month:- {inline.month}</li><li>Topic:- {inline.topic}</li><li>Description:- {inline.description}</li>"

                })



            inline_html = ''.join([info['inline_data'] for info in syllabus_info])



            data.append({

                'id': global_index,

                'date': o.date.date() if o.date else '',

                'syllabus': ' '.join([info['syllabus'] for info in syllabus_info]),

                'inline_data': inline_html,

                'actions': self._get_actions(o)

            })

        return data

    def get(self, request, *args, **kwargs):

        start = int(request.GET.get('start', 0))  

        length = int(request.GET.get('length', 10))

        queryset = self.filter_queryset(self.queryset)

        paginator = Paginator(queryset, length)

        page_number = (start // length) + 1  

        paginated_queryset = paginator.get_page(page_number)

        data = self.prepare_results(paginated_queryset,start)

        response_data = {

            'draw': int(request.GET.get('draw', 0)),  

            'recordsTotal': queryset.count(),  

            'recordsFiltered': paginator.count,

            'data': data  

        }

        return JsonResponse(response_data)

    

# ----------------------------------------------------------------- BASIC_FEE CRUD ----------------------------------------------------------------------------------



class BasicFeeCreateView(SuperUserRequiredMixin,CreateView):

    model = models.BasicFee

    form_class = forms.BasicFeeForm

    template_name = "adminapp/basicfee_add.html"

    success_url = reverse_lazy("adminapp:basicfee_list")

    

    def get_context_data(self, **kwargs):

        context = super().get_context_data(**kwargs)

        context["standard"] = models.Standard.objects.all() 

        return context



    def form_valid(self, form):

        obj = form.save()

        inlinename = self.request.POST.getlist('inlinename')

        amount = self.request.POST.getlist('amount')

        for name,inamount in zip(inlinename,amount):

            inline = models.BasicFeeInline.objects.create(basicfee=obj,name=name,amount=inamount)

        messages.success(self.request,"Basic Fee Added Successfully")

        return super().form_valid(form)

    

    def form_invalid(self, form):

        response = super().form_invalid(form)

        messages.error(self.request,'Error, Please Try Again')

        return response

    

class BasicFeeListView(SuperUserRequiredMixin,ListView):

    model = models.BasicFee

    template_name = "adminapp/basicfee_list.html"

    context_object_name = "basicfee_data"

    

    def get_queryset(self):

        qs = super().get_queryset()

        qs = self.model.objects.order_by('-id')

        return qs

    

class BasicFeeUpdateView(SuperUserRequiredMixin,UpdateView):

    model = models.BasicFee

    form_class = forms.BasicFeeForm

    template_name = "adminapp/basicfee_update.html"

    success_url = reverse_lazy("adminapp:basicfee_list")

    

    def get_context_data(self, **kwargs):

        context = super().get_context_data(**kwargs)

        context["standard"] = models.Standard.objects.all() 

        context["inline"] = models.BasicFeeInline.objects.filter(basicfee=self.get_object()) 

        return context

    

    def form_valid(self, form):

        obj = form.save() 

        inlinename = self.request.POST.getlist('inlinename')

        amount = self.request.POST.getlist('amount') 

        models.BasicFeeInline.objects.filter(basicfee=self.get_object()).delete()

        for name,inamount in zip(inlinename,amount):

            inline = models.BasicFeeInline.objects.create(basicfee=obj,name=name,amount=inamount)

        messages.success(self.request,"Basic Fee Updated Successfully")

        return super().form_valid(form)

    

    def form_invalid(self, form):

        response = super().form_invalid(form)

        messages.error(self.request,'Error, Please Try Again')

        return response

    

class BasicFeeDeleteView(SuperUserRequiredMixin,DeleteView):

    model = models.BasicFee

    template_name = "adminapp/basicfee_list.html"

    success_url = reverse_lazy("adminapp:basicfee_list")

    

    def form_valid(self, form):

        form

        messages.success(self.request,"Basic Fee Deleted Successfully")

        return super().form_valid(form)

    

    def form_invalid(self, form):

        response = super().form_invalid(form)

        messages.error(self.request,'Error, Please Try Again')

        return response



class BasicFeeDataTableAjaxView(SuperUserRequiredMixin,DataTableMixin,View):

    model = models.BasicFee

    queryset = models.BasicFee.objects.all().order_by('-id')

    

    def _get_actions(self, obj):

        """Get action buttons w/links."""

        return f'<a href="{obj.get_update_url()}" title="Edit" class="btn btn-primary btn-xs"><i class="fa fa-edit"></i></a> <a data-title="{obj}" title="Delete" onclick="showDeletemodal({obj.id})" data-bs-toggle="modal" class="btn btn-danger btn-xs btn-delete"><i class="fa fa-trash" style="color:white";></i></a>'

    def filter_queryset(self, qs):

        """Return the list of items for this view."""

        start_date = self.request.GET.get('start_date')

        end_date = self.request.GET.get('end_date')

        if self.search:

            return qs.filter(

                #  Q(state__icontains=self.search) |

                Q(name__icontains=self.search) |

                Q(standard__name__icontains=self.search) |

                Q(term__icontains=self.search) 

            )

        if start_date and end_date:

            start_date = parse_date(start_date)

            end_date = parse_date(end_date)

            qs = qs.filter(created_at__gte=start_date, created_at__lte=end_date)

            return qs

        return qs

    def prepare_results(self, qs,start_index):

        data = []

        for index,o in enumerate(qs):

            global_index = start_index + index + 1

            fee_detail = f"""<li>Admission Fee : {o.admission_fee if o.admission_fee else 0}</li>

                            <li>Caution Fee : {o.caution_fee if o.caution_fee else 0}</li>

                            <li>Stationary Fee : {o.stationary_fee if o.stationary_fee else 0}</li>

                            <li>Tution Fee : {o.tution_fee if o.tution_fee else 0}</li>

                            <li>Camp/Outing Fee : {o.camp_fee if o.camp_fee else 0}</li>

                            <li>Sports Fee : {o.sports_fee if o.sports_fee else 0}</li>

                            <li>Transport Fee : {o.transport_fee if o.transport_fee else 0}</li>

                            <li>Lunch Fee : {o.lunch_fee if o.lunch_fee else 0}</li>

                            <li>Function Fee : {o.function_fee if o.function_fee else 0}</li>

                            <li>Other Fee : {o.other_fee if o.other_fee else 0}</li>"""

            new_student = "(For New Student)" if o.for_new_student else "(For Old Student)"
            
            data.append({

                'id': global_index,

                'name': o.name + ' ' + new_student,

                'standard': o.standard.name if o.standard else '',

                'term': o.term,

                'fee_detail': fee_detail,

                'actions': self._get_actions(o)

            })

        return data

    def get(self, request, *args, **kwargs):

        start = int(request.GET.get('start', 0))  

        length = int(request.GET.get('length', 10))

        queryset = self.filter_queryset(self.queryset)

        paginator = Paginator(queryset, length)

        page_number = (start // length) + 1  

        paginated_queryset = paginator.get_page(page_number)

        data = self.prepare_results(paginated_queryset,start)

        response_data = {

            'draw': int(request.GET.get('draw', 0)),  

            'recordsTotal': queryset.count(),  

            'recordsFiltered': paginator.count,

            'data': data  

        }

        return JsonResponse(response_data)

    

# ----------------------------------------------------------------- STUDENT_FEE_DETAIL CRUD ----------------------------------------------------------------------------------

#  Incomplete 



class StudentFeeDetailCreateView(SuperUserRequiredMixin,CreateView):

    model = models.StudentFeeDetail

    form_class = forms.StudentFeeDetailForm

    template_name = "adminapp/studentfeedetail_add.html"

    success_url = reverse_lazy("adminapp:studentfeedetail_list")

    

    def get_context_data(self, **kwargs):

        context = super().get_context_data(**kwargs)

        context["standard"] = models.Standard.objects.all() 

        return context



    def form_valid(self, form):

        obj = form.save() 

        inlinename = self.request.POST.getlist('inlinename')

        amount = self.request.POST.getlist('amount')

        for name,inamount in zip(inlinename,amount):

            inline = models.BasicFeeInline.objects.create(basicfee=obj,name=name,amount=inamount)

        messages.success(self.request,"Student Fee Detail Added Successfully")

        return super().form_valid(form)

    

    def form_invalid(self, form):

        response = super().form_invalid(form)

        messages.error(self.request,'Error, Please Try Again')

        return response

    

class StudentFeeDetailListView(SuperUserRequiredMixin,ListView):

    model = models.StudentFeeDetail

    template_name = "adminapp/studentfeedetail_list.html"

    context_object_name = "studentfeedetail_data"

    

    def get_context_data(self, **kwargs):

        context = super().get_context_data(**kwargs)

        context["students"] = models.Student.objects.filter(is_registered=True).order_by('first_name')

        return context



    def get_queryset(self):

        qs = super().get_queryset()

        qs = self.model.objects.order_by('-id')

        return qs

    

class StudentFeeDetailUpdateView(SuperUserRequiredMixin,UpdateView):

    model = models.StudentFeeDetail

    form_class = forms.StudentFeeDetailForm

    template_name = "adminapp/studentfeedetail_update.html"

    success_url = reverse_lazy("adminapp:studentfeedetail_list")

    

    def get_context_data(self, **kwargs):

        context = super().get_context_data(**kwargs)

        context["standard"] = models.Standard.objects.all() 

        context["inline"] = models.BasicFeeInline.objects.filter(basicfee=self.get_object()) 

        return context

    

    def form_valid(self, form):

        obj = form.save()

        inlinename = self.request.POST.getlist('inlinename')

        amount = self.request.POST.getlist('amount')

        models.BasicFeeInline.objects.filter(basicfee=self.get_object()).delete()

        for name,inamount in zip(inlinename,amount):

            inline = models.BasicFeeInline.objects.create(basicfee=obj,name=name,amount=inamount)

        messages.success(self.request,"Student Fee Detail Updated Successfully")

        return super().form_valid(form)

    

    def form_invalid(self, form):

        response = super().form_invalid(form)

        messages.error(self.request,'Error, Please Try Again')

        return response

    

class StudentFeeDetailDeleteView(SuperUserRequiredMixin,DeleteView):

    model = models.StudentFeeDetail

    template_name = "adminapp/studentfeedetail_list.html"

    success_url = reverse_lazy("adminapp:studentfeedetail_list")

    

    def form_valid(self, form):

        form

        messages.success(self.request,"Student Fee Detail Deleted Successfully")

        return super().form_valid(form)

    

    def form_invalid(self, form):

        response = super().form_invalid(form)

        messages.error(self.request,'Error, Please Try Again')

        return response



class StudentFeeDetailView(SuperUserRequiredMixin,DetailView):

    model = models.Student

    template_name = "adminapp/studentfeedetail_detail.html"

    

    def get_context_data(self, **kwargs):

        context = super().get_context_data(**kwargs)

        data_id = self.get_object().id

        data_standard = self.get_object().standard

        student = models.Student.objects.get(id=data_id)

        context["data"] = student

        

        basicfee_term_1 = models.BasicFee.objects.filter(standard=data_standard, term="Term 1").first()

        basicfee_term_2 = models.BasicFee.objects.filter(standard=data_standard, term="Term 2").first()

        

        total_term_1 = 0

        if basicfee_term_1:

            total_term_1 = sum(

                (fee or 0) for fee in [

                    basicfee_term_1.admission_fee,

                    basicfee_term_1.caution_fee,

                    basicfee_term_1.stationary_fee,

                    basicfee_term_1.tution_fee,

                    basicfee_term_1.function_fee,

                    basicfee_term_1.late_charge

                ]

            )

        total_term_2 = 0

        if basicfee_term_2:

            total_term_2 = sum(

                (fee or 0) for fee in [

                    basicfee_term_2.admission_fee,

                    basicfee_term_2.caution_fee,

                    basicfee_term_2.stationary_fee,

                    basicfee_term_2.tution_fee,

                    basicfee_term_2.function_fee,

                    basicfee_term_2.late_charge

                ]

            )

        # studentfee_detail = models.StudentFeeDetail.objects.filter(student=student)

        # context['studentfee_detail'] = studentfee_detail

        

        context['basicfee_term_1'] = basicfee_term_1

        context['basicfee_term_2'] = basicfee_term_2

        context['total_term_1'] = total_term_1

        context['total_term_2'] = total_term_2

        

        context['term_1_status'] = "Paid" if basicfee_term_1 and basicfee_term_1.studentfeedetail_set.filter(student=student, is_paid=True).exists() else "Pending"

        context['term_2_status'] = "Paid" if basicfee_term_2 and basicfee_term_2.studentfeedetail_set.filter(student=student, is_paid=True).exists() else "Pending"

        

        print(f' ==> [Line 3347]: \033[38;2;157;43;125m[context]\033[0m({type(context).__name__}) = \033[38;2;111;206;170m{context}\033[0m')

        return context

    

    def post(self,request,*args,**kwargs):

        student = self.request.POST.get('student')

        is_paid = self.request.POST.get('is_paid')

        term = self.request.POST.get('term')

        print(f' ==> [Line 3300]: \033[38;2;86;49;121m[term]\033[0m({type(term).__name__}) = \033[38;2;103;60;209m{term}\033[0m')

        pay_mode = self.request.POST.get('pay_mode')

        description = self.request.POST.get('description')

        student_data = models.Student.objects.get(id=student)

        is_paid = True if is_paid == "on" else False

        status = "Paid" if is_paid == "on" else "Pending"

        basicfee_term = models.BasicFee.objects.filter(standard=student_data.standard, term=term).first()

        try:

            basicfee_data = models.StudentFeeDetail.objects.get(student=student,basicfee__term=term)

            basicfee_data.is_paid = is_paid

            basicfee_data.basicfee = basicfee_term

            basicfee_data.pay_mode  = pay_mode 

            basicfee_data.description  = description 

            basicfee_data.status = status

            basicfee_data.save()

            messages.success(self.request,"Student Fee Detail Updated Successfully")

            print("updated")

        except:

            fee = models.StudentFeeDetail.objects.create(student=student_data,

                                                basicfee=basicfee_term,

                                                is_paid=is_paid,

                                                pay_mode=pay_mode,

                                                description=description,

                                                )

            messages.success(self.request,"Student Fee Detail Updated Successfully")

            print("created")

            

        return redirect("adminapp:studentfeedetail_detail",pk=self.get_object().pk)

    

class StudentFeeDetailDataTableAjaxView(SuperUserRequiredMixin,DataTableMixin,View):

    model = models.Student

    queryset = models.Student.objects.all().order_by('-id')

    

    def _get_actions(self, obj):

        """Get action buttons w/links."""

        return f'<a href="{obj.get_detail_url()}" title="Edit" class="btn btn-primary btn-xs"><i class="fa fa-arrow-right"></i></a> '

    def filter_queryset(self, qs):

        """Return the list of items for this view."""

        start_date = self.request.GET.get('start_date')

        end_date = self.request.GET.get('end_date')

        if self.search:

            return qs.filter(

                #  Q(state__icontains=self.search) |

                Q(first_name__icontains=self.search) |

                Q(last_name__icontains=self.search) |

                Q(standard__name__icontains=self.search) 

            )

        if start_date and end_date:

            start_date = parse_date(start_date)

            end_date = parse_date(end_date)

            qs = qs.filter(created_at__gte=start_date, created_at__lte=end_date)

            return qs

        return qs

    def prepare_results(self, qs,start_index):

        data = []

        for index,o in enumerate(qs):

            global_index = start_index + index + 1

            

            data.append({

                'id': global_index,

                'image': o.image.url if o.image else '',

                'name': o.first_name if o.first_name else '' + ' ' + o.last_name if o.last_name else '',

                'standard': o.standard.name if o.standard else '',

                'actions': self._get_actions(o)

            })

        return data

    def get(self, request, *args, **kwargs):

        start = int(request.GET.get('start', 0))  

        length = int(request.GET.get('length', 10))

        queryset = self.filter_queryset(self.queryset)

        paginator = Paginator(queryset, length)

        page_number = (start // length) + 1  

        paginated_queryset = paginator.get_page(page_number)

        data = self.prepare_results(paginated_queryset,start)

        response_data = {

            'draw': int(request.GET.get('draw', 0)),  

            'recordsTotal': queryset.count(),  

            'recordsFiltered': paginator.count,

            'data': data  

        }

        return JsonResponse(response_data)

    



# ----------------------------------------------------------------- IDCARD_TEMPLATE CRUD ----------------------------------------------------------------------------------



class IDCardTemplateCreateView(SuperUserRequiredMixin,CreateView):

    model = models.IDCardTemplate

    form_class = forms.IDCardTemplateForm

    template_name = "adminapp/idcardtemplate_add.html"

    success_url = reverse_lazy("adminapp:idcardtemplate_list")

    

    def get_context_data(self, **kwargs):

        context = super().get_context_data(**kwargs)

        context["users"] = models.User.objects.all() 

        return context



    def form_valid(self, form):

        form

        messages.success(self.request,"ID Card Template Added Successfully")

        return super().form_valid(form)

    

    def form_invalid(self, form):

        response = super().form_invalid(form)

        messages.error(self.request,'Error, Please Try Again')

        return response

    

class IDCardTemplateListView(SuperUserRequiredMixin,ListView):

    model = models.IDCardTemplate

    template_name = "adminapp/idcardtemplate_list.html"

    context_object_name = "idcardtemplate_data"

    

    def get_context_data(self, **kwargs):

        context = super().get_context_data(**kwargs)

        context["idcard_data"] = models.IDCardTemplate.objects.first() 

        return context

    

class IDCardTemplateUpdateView(SuperUserRequiredMixin,UpdateView):

    model = models.IDCardTemplate

    form_class = forms.IDCardTemplateForm

    template_name = "adminapp/idcardtemplate_update.html"

    success_url = reverse_lazy("adminapp:idcardtemplate_list")

    

    def get_context_data(self, **kwargs):

        context = super().get_context_data(**kwargs)

        context["users"] = models.User.objects.all() 

        return context

    

    def form_valid(self, form):

        staff = self.get_object()
        for field in ['image']:
            new_file = form.cleaned_data.get(field)
            old_file = getattr(staff, field)
            if new_file and old_file and new_file != old_file:
                old_path = os.path.join(settings.MEDIA_ROOT, str(old_file))
                if os.path.isfile(old_path):
                    os.remove(old_path)

        messages.success(self.request,"ID Card Template Updated Successfully")

        return super().form_valid(form)

    

    def form_invalid(self, form):

        response = super().form_invalid(form)

        messages.error(self.request,'Error, Please Try Again')

        return response

    

class IDCardTemplateDeleteView(SuperUserRequiredMixin,DeleteView):

    model = models.IDCardTemplate

    template_name = "adminapp/idcardtemplate_list.html"

    success_url = reverse_lazy("adminapp:idcardtemplate_list")

    

    def form_valid(self, form):

        event = self.get_object()
        for field in ['image']:
            file = getattr(event, field)
            if file:
                file_path = os.path.join(settings.MEDIA_ROOT, str(file))
                if os.path.isfile(file_path):
                    os.remove(file_path)

        messages.success(self.request,"ID Card Template Deleted Successfully")

        return super().form_valid(form)



    def form_invalid(self, form):

        response = super().form_invalid(form)

        messages.error(self.request,'Error, Please Try Again')

        return response



# ----------------------------------------------------------------- IDCARD_PAGE CRUD ----------------------------------------------------------------------------------

   

from reportlab.lib.pagesizes import letter

from reportlab.pdfgen import canvas

import io 

import zipfile

from urllib.parse import quote 

# from weasyprint import HTML 

from xhtml2pdf import pisa

import base64



class IDCardGenerationView(SuperUserRequiredMixin,TemplateView):

    template_name = "adminapp/idcardgeneration.html"

    

    def get_context_data(self, **kwargs):

        context = super().get_context_data(**kwargs)

        context["students"] = models.Student.objects.all()

        context["standard"] = models.Standard.objects.all()

        return context

    

    def post(self,request,*args,**kwargs):

        student_id = self.request.POST.getlist('student')

        print(f' ==> [Line 3524]: \033[38;2;90;36;243m[student_id]\033[0m({type(student_id).__name__}) = \033[38;2;43;149;85m{student_id}\033[0m')

        from_date = self.request.POST.get('from_date')

        print(f' ==> [Line 3527]: \033[38;2;154;255;75m[from_date]\033[0m({type(from_date).__name__}) = \033[38;2;15;123;116m{from_date}\033[0m')

        to_date = self.request.POST.get('to_date')

        print(f' ==> [Line 3529]: \033[38;2;249;99;156m[to_date]\033[0m({type(to_date).__name__}) = \033[38;2;36;240;157m{to_date}\033[0m')

        zip_buffer = io.BytesIO()

        students = [models.Student.objects.get(id=student_id) for student_id in student_id]

        if not student_id and from_date and to_date:

            students = models.Student.objects.filter(admission_date__gte=from_date, admission_date__lte=to_date)

        else:

            students = models.Student.objects.filter(id__in=student_id)

        

        if not students:

            messages.error(request, "Error, No students available in that duration.")

            return redirect("adminapp:idcard_generation")

        

        with open("static/parentapp/images/lilylogo.svg", "rb") as image_file:

            logo_base64 = base64.b64encode(image_file.read()).decode('utf-8')

            

        with zipfile.ZipFile(zip_buffer, 'w', zipfile.ZIP_DEFLATED) as zip_file:

            for student in students:

                template = models.IDCardTemplate.objects.first() 

                context = {'student': student, 'template': template,'logo_base64': logo_base64}

                html_content = render_to_string('adminapp/newicard.html', context)



                pdf_buffer = io.BytesIO()

                pisa_status = pisa.CreatePDF(html_content, dest=pdf_buffer)



                if pisa_status.err:

                    print(f"Error generating PDF for student {student.first_name}")

                    continue



                pdf_filename = f"id_card_{student.first_name}.pdf"

                zip_file.writestr(pdf_filename, pdf_buffer.getvalue())

                

        zip_buffer.seek(0)

        # Create a response for the ZIP file download

        response = HttpResponse(zip_buffer, content_type='application/zip')

        response['Content-Disposition'] = f'attachment; filename={quote("id_cards.zip")}'

        return response

            

            

            

def get_students_by_standard(request,id):

    students = models.Student.objects.filter(standard_id=id)

    print(f' ==> [Line 3531]: \033[38;2;226;123;99m[students]\033[0m({type(students).__name__}) = \033[38;2;140;97;42m{students}\033[0m')

    student_data = [{

        'id': student.id,

        'first_name': student.first_name,

        'last_name': student.last_name

    } for student in students]

    return JsonResponse({'students': student_data})



class ICardView(SuperUserRequiredMixin,DetailView):
    model = models.Student
    template_name = "adminapp/icard.html"
    context_object_name = "data"

    

class IDCardView(SuperUserRequiredMixin,TemplateView):

    template_name = "adminapp/idcard.html"

    

from django.template.loader import render_to_string

def download_student_pdf(request, id):

    student = get_object_or_404(models.Student, id=id)  # Fetch student by ID

    context = {

        'student': student,

    }

    html = render_to_string('adminapp/icard.html', context)

    

    response = HttpResponse(content_type='application/pdf')

    response['Content-Disposition'] = f'attachment; filename=student_{student.admission_id}_id_card.pdf'

    

    pisa_status = pisa.CreatePDF(html, dest=response)

    

    if pisa_status.err:

        return HttpResponse('Error generating PDF', status=500)

    return response



# ----------------------------------------------------------------- STUDENT_ATTENDANCE CRUD ----------------------------------------------------------------------------------

    

class StudentMarkAttendance(SuperUserRequiredMixin,TemplateView):

    template_name = "adminapp/studentlistattendance.html"

    

    def get_context_data(self, **kwargs):

        context = super().get_context_data(**kwargs)

        standard = self.request.GET.get('standard')

        context["standard"] = models.Standard.objects.all()

        if standard:

            context["students"] = models.Student.objects.filter(standard_id=standard)

            context["selected_standard"] = int(standard)

        else:

            context["selected_standard"] = None

            context["students"] = models.Student.objects.all()

        return context

    

    def post(self,request,*args,**kwargs):

        date = self.request.POST.get('date')

        student = self.request.POST.getlist('student')

        status = self.request.POST.getlist('status')

        remark = self.request.POST.getlist('remark')

        for instudent,instatus,inremark in zip(student,status,remark):

            student_data = models.Student.objects.get(id=instudent)

            try:

                data = models.StudentAttendance.objects.get(date=date,student=student_data)

                data.status = instatus

                data.remark = inremark

                data.save()

            except:

                attendance = models.StudentAttendance.objects.create(date=date,

                                                                    student=student_data,

                                                                    status=instatus,

                                                                    remark=inremark,

                                                                    )

                

        messages.success(self.request,"Attendance Marked Successfully")

        return redirect("adminapp:studentmark_attendance")

    

from calendar import monthrange

from collections import defaultdict



class StudentListAttendance(SuperUserRequiredMixin,TemplateView):

    template_name = "adminapp/studentmarkattendance.html"

    

    def get_context_data(self, **kwargs):

        context = super().get_context_data(**kwargs)

        context["standard"] = models.Standard.objects.all()

        standard = self.request.GET.get('standard')

        month = self.request.GET.get('month')

        if standard and month:

            students = models.Student.objects.filter(standard_id=standard)

            year, month_num = map(int, month.split('-'))

            days_in_month = range(1, monthrange(year, month_num)[1] + 1)

            

            attendance_data = {} 

            attendance_counts = {}

            

            for student in students:

                attendance = models.StudentAttendance.objects.filter(

                    student=student, date__month=month_num, date__year=year

                )



                student_attendance = {}

                for day in days_in_month:

                    day_attendance = attendance.filter(date__day=day).first()

                    if day_attendance:

                        student_attendance[day] = day_attendance.status

                    else:

                        student_attendance[day] = None



                attendance_data[student.id] = student_attendance

                if student.id not in attendance_counts:

                    attendance_counts[student.id] = {'present': 0, 'late': 0, 'halfday': 0, 'absent': 0, 'holiday': 0}



                for day in days_in_month:

                    status = student_attendance.get(day)

                    if status:

                        attendance_counts[student.id][status] += 1

           

                

            context["students"] = students

            context["attendance_data"] = attendance_data

            context["attendance_counts"] = attendance_counts

            context["days_in_month"] = days_in_month

        

        return context

    

# --------------------------------------------------STUDENT_PARENT_LOGIN CRUD ----------------------------------------------------------------------------------



class StudentParentLogin(SuperUserRequiredMixin,TemplateView):

    template_name = "adminapp/student_parent_login.html"

    

    def get_context_data(self, **kwargs):

        context = super().get_context_data(**kwargs)

        context["standard"] = models.Standard.objects.all()

        standard = self.request.GET.get('standard')

        if standard:

            students = models.Student.objects.filter(standard_id=standard)

            context["selected_standard"] = int(standard)

        else:

            context["selected_standard"] = None

            students = models.Student.objects.all()

            

        paginator = Paginator(students, 10)  

        page_number = self.request.GET.get('page')

        page_obj = paginator.get_page(page_number)

        context['students'] = page_obj

        context['is_paginated'] = page_obj.has_other_pages()

        return context

    

    def post(self,request,*args,**kwargs):

        student = self.request.POST.get('student')

        username = self.request.POST.get('username')

        password = self.request.POST.get('password') 

        try:
            user = models.User.objects.get(username=username)
            stu = models.Student.objects.get(id=student)
            stu.is_parentlogin = True 
            stu.user = user
            stu.save()
            subject = f"Welcome Aboard,{user.username}"
            message = f"Your Account has been created and your Credentials are Username: {user.username} and Password: {password}. Thank you for connecting with us."
            from_email = settings.EMAIL_HOST_USER
            recipient_list = [user.username]
            send_mail(subject,message,from_email,recipient_list)
            messages.success(self.request,"Parent Login Added Successfully")
        except Exception as e:
            print("error",e)
            messages.error(self.request,"Error, Parent's Email isn't Available")

        return redirect("adminapp:studentparent_login")

    

def StudentParentLoginDelete(request,pk):

    try:

        student = models.Student.objects.get(id=pk)

        username = student.firstparent_email

        user = models.User.objects.get(username=username)

        student.is_parentlogin = False

        student.user = None

        student.save()


        messages.success(request,"Parent Login Deleted Successfully")

        return redirect("adminapp:studentparent_login")

    except Exception as e:

        print("Error" ,e)
        messages.error(request,f"Error, Student Not Available")

        return redirect("adminapp:studentparent_login")

        

# ----------------------------------------------------------------- BLOGs CRUD ----------------------------------------------------------------------------------



class BlogCreateView(SuperUserRequiredMixin,CreateView):

    model = models.Blog

    form_class = forms.BlogForm

    template_name = "adminapp/blog_add.html"

    success_url = reverse_lazy("adminapp:blog_list")

    

    def get_context_data(self, **kwargs):

        context = super().get_context_data(**kwargs)

        context["standard"] = models.Standard.objects.all() 

        context["staff"] = models.Staff.objects.all() 

        return context



    def form_valid(self, form):

        obj = form.save()

        

        messages.success(self.request,"Blog Added Successfully")

        return super().form_valid(form)

    

    def form_invalid(self, form):

        response = super().form_invalid(form)

        messages.error(self.request,"Error, Please try after sometime")

        return response

    

class BlogListView(SuperUserRequiredMixin,ListView):

    model = models.Blog

    template_name = "adminapp/blog_list.html"

    context_object_name = "blog_data"

    

    def get_queryset(self):

        qs = super().get_queryset()

        qs = self.model.objects.order_by('-id')

        return qs

    

class BlogUpdateView(SuperUserRequiredMixin,UpdateView):

    model = models.Blog

    form_class = forms.BlogForm

    template_name = "adminapp/blog_update.html"

    success_url = reverse_lazy("adminapp:blog_list")

    

    def get_context_data(self, **kwargs):

        context = super().get_context_data(**kwargs)

        context["staff"] = models.Staff.objects.all() 

        context["standard"] = models.Standard.objects.all() 

        return context

    

    def form_valid(self, form):
        staff = self.get_object()
        for field in ['image']:
            new_file = form.cleaned_data.get(field)
            old_file = getattr(staff, field)
            if new_file and old_file and new_file != old_file:
                old_path = os.path.join(settings.MEDIA_ROOT, str(old_file))
                if os.path.isfile(old_path):
                    os.remove(old_path)
        obj = form.save() 

        messages.success(self.request,"Blog Updated Successfully")

        return super().form_valid(form)

    

    def form_invalid(self, form):

        response = super().form_invalid(form)

        messages.error(self.request,"Error, Please try after sometime")

        return response

    

class BlogDeleteView(SuperUserRequiredMixin,DeleteView):

    model = models.Blog

    template_name = "adminapp/blog_list.html"

    success_url = reverse_lazy("adminapp:blog_list")

    

    def form_valid(self, form):
        event = self.get_object()
        for field in ['image']:
            file = getattr(event, field)
            if file:
                file_path = os.path.join(settings.MEDIA_ROOT, str(file))
                if os.path.isfile(file_path):
                    os.remove(file_path)
        messages.success(self.request,"Blog Deleted Successfully")

        return super().form_valid(form)



    def form_invalid(self, form):

        response = super().form_invalid(form)

        messages.error(self.request,"Error, Please try after sometime")

        return response



class BlogDataTableAjaxView(SuperUserRequiredMixin,DataTableMixin,View):

    model = models.Blog

    queryset = models.Blog.objects.all().order_by('-id')

    

    def _get_actions(self, obj):

        """Get action buttons w/links."""

        return f'<a href="{obj.get_update_url()}" title="Edit" class="btn btn-primary btn-xs"><i class="fa fa-edit"></i></a> <a data-title="{obj}" title="Delete" onclick="showDeletemodal({obj.id})" data-bs-toggle="modal" class="btn btn-danger btn-xs btn-delete"><i class="fa fa-trash" style="color:white";></i></a>'

    def filter_queryset(self, qs):

        """Return the list of items for this view."""

        start_date = self.request.GET.get('start_date')

        end_date = self.request.GET.get('end_date')

        if self.search:

            return qs.filter(

                #  Q(state__icontains=self.search) |

                Q(title__icontains=self.search) |

                Q(description__icontains=self.search) 

            )

        if start_date and end_date:

            start_date = parse_date(start_date)

            end_date = parse_date(end_date)

            qs = qs.filter(created_at__gte=start_date, created_at__lte=end_date)

            return qs

        return qs

    def prepare_results(self, qs,start_index):

        data = []

        for index,o in enumerate(qs):

            global_index = start_index + index + 1

            data.append({

                'id': global_index,

                'date': o.date if o.date else '',

                'title': o.title,

                'description': o.description,

                'image': o.image.url if o.image else '',

                'actions': self._get_actions(o)

            })

        return data

    def get(self, request, *args, **kwargs):

        start = int(request.GET.get('start', 0))  

        length = int(request.GET.get('length', 10))

        queryset = self.filter_queryset(self.queryset)

        paginator = Paginator(queryset, length)

        page_number = (start // length) + 1  

        paginated_queryset = paginator.get_page(page_number)

        data = self.prepare_results(paginated_queryset,start)

        response_data = {

            'draw': int(request.GET.get('draw', 0)),  

            'recordsTotal': queryset.count(),  

            'recordsFiltered': paginator.count,

            'data': data  

        }

        return JsonResponse(response_data)

    

# ----------------------------------------------------------------- TESTIMONIAL CRUD ----------------------------------------------------------------------------------



class TestimonialCreateView(SuperUserRequiredMixin,CreateView):

    model = models.Testimonial

    form_class = forms.TestimonialForm

    template_name = "adminapp/testimonial_add.html"

    success_url = reverse_lazy("adminapp:testimonial_list")

    

    def get_context_data(self, **kwargs):

        context = super().get_context_data(**kwargs)

        context["standard"] = models.Standard.objects.all() 

        return context



    def form_valid(self, form):

        obj = form.save()

        messages.success(self.request,"Testimonial Added Successfully")

        return super().form_valid(form)

    

    def form_invalid(self, form):

        response = super().form_invalid(form)

        messages.error(self.request,"Error, Please try after sometime")

        return response

    

class TestimonialListView(SuperUserRequiredMixin,ListView):

    model = models.Testimonial

    template_name = "adminapp/testimonial_list.html"

    context_object_name = "testimonial_data"

    

    def get_queryset(self):

        qs = super().get_queryset()

        qs = self.model.objects.order_by('-id')

        return qs

    

class TestimonialUpdateView(SuperUserRequiredMixin,UpdateView):

    model = models.Testimonial

    form_class = forms.TestimonialForm

    template_name = "adminapp/testimonial_update.html"

    success_url = reverse_lazy("adminapp:testimonial_list")

    

    def get_context_data(self, **kwargs):

        context = super().get_context_data(**kwargs)

        context["standard"] = models.Standard.objects.all() 

        return context

    

    def form_valid(self, form):
        staff = self.get_object()
        for field in ['image']:
            new_file = form.cleaned_data.get(field)
            old_file = getattr(staff, field)
            if new_file and old_file and new_file != old_file:
                old_path = os.path.join(settings.MEDIA_ROOT, str(old_file))
                if os.path.isfile(old_path):
                    os.remove(old_path)
        obj = form.save() 

        messages.success(self.request,"Testimonial Updated Successfully")

        return super().form_valid(form)

    

    def form_invalid(self, form):

        response = super().form_invalid(form)

        messages.error(self.request,"Error, Please try after sometime")

        return response

    

class TestimonialDeleteView(SuperUserRequiredMixin,DeleteView):

    model = models.Testimonial

    template_name = "adminapp/testimonial_list.html"

    success_url = reverse_lazy("adminapp:testimonial_list")

    

    def form_valid(self, form):
        event = self.get_object()
        for field in ['image']:
            file = getattr(event, field)
            if file:
                file_path = os.path.join(settings.MEDIA_ROOT, str(file))
                if os.path.isfile(file_path):
                    os.remove(file_path)
        messages.success(self.request,"Testimonial Deleted Successfully")

        return super().form_valid(form)



    def form_invalid(self, form):

        response = super().form_invalid(form)

        messages.error(self.request,"Error, Please try after sometime")

        return response



class TestimonialDataTableAjaxView(SuperUserRequiredMixin,DataTableMixin,View):

    model = models.Testimonial

    queryset = models.Testimonial.objects.all().order_by('-id')

    

    def _get_actions(self, obj):

        """Get action buttons w/links."""

        return f'<a href="{obj.get_update_url()}" title="Edit" class="btn btn-primary btn-xs"><i class="fa fa-edit"></i></a> <a data-title="{obj}" title="Delete" onclick="showDeletemodal({obj.id})" data-bs-toggle="modal" class="btn btn-danger btn-xs btn-delete"><i class="fa fa-trash" style="color:white";></i></a>'

    def filter_queryset(self, qs):

        """Return the list of items for this view."""

        start_date = self.request.GET.get('start_date')

        end_date = self.request.GET.get('end_date')

        if self.search:

            return qs.filter(

                #  Q(state__icontains=self.search) |

                Q(name__icontains=self.search) |

                Q(occupation__icontains=self.search) |

                Q(description__icontains=self.search) 

            )

        if start_date and end_date:

            start_date = parse_date(start_date)

            end_date = parse_date(end_date)

            qs = qs.filter(created_at__gte=start_date, created_at__lte=end_date)

            return qs

        return qs

    def prepare_results(self, qs,start_index):

        data = []

        for index,o in enumerate(qs):

            global_index = start_index + index + 1

            data.append({

                'id': global_index,

                'name': o.name,

                'occupation': o.occupation,

                'description': o.description,

                'image': o.image.url if o.image else '',

                'actions': self._get_actions(o)

            })

        return data

    def get(self, request, *args, **kwargs):

        start = int(request.GET.get('start', 0))  

        length = int(request.GET.get('length', 10))

        queryset = self.filter_queryset(self.queryset)

        paginator = Paginator(queryset, length)

        page_number = (start // length) + 1  

        paginated_queryset = paginator.get_page(page_number)

        data = self.prepare_results(paginated_queryset,start)

        response_data = {

            'draw': int(request.GET.get('draw', 0)),  

            'recordsTotal': queryset.count(),  

            'recordsFiltered': paginator.count,

            'data': data  

        }

        return JsonResponse(response_data)

    

# ----------------------------------------------------------------- TESTIMONIAL_VIDEO CRUD ----------------------------------------------------------------------------------



class TestimonialVideoCreateView(SuperUserRequiredMixin,CreateView):

    model = models.TestimonialVideo

    form_class = forms.TestimonialVideoForm

    template_name = "adminapp/testimonialvideo_add.html"

    success_url = reverse_lazy("adminapp:testimonialvideo_list")

    

    def get_context_data(self, **kwargs):

        context = super().get_context_data(**kwargs)

        context["standard"] = models.Standard.objects.all() 

        return context



    def form_valid(self, form):

        obj = form.save()

        messages.success(self.request,"Testimonial Video Added Successfully")

        return super().form_valid(form)

    

    def form_invalid(self, form):

        response = super().form_invalid(form)

        messages.error(self.request,"Error, Please try after sometime")

        return response

    

class TestimonialVideoListView(SuperUserRequiredMixin,ListView):

    model = models.TestimonialVideo

    template_name = "adminapp/testimonialvideo_list.html"

    context_object_name = "testimonialvideo_data"

    

    def get_queryset(self):

        qs = super().get_queryset()

        qs = self.model.objects.order_by('-id')

        return qs

    

class TestimonialVideoUpdateView(SuperUserRequiredMixin,UpdateView):

    model = models.TestimonialVideo

    form_class = forms.TestimonialVideoForm

    template_name = "adminapp/testimonialvideo_update.html"

    success_url = reverse_lazy("adminapp:testimonialvideo_list")

    

    def get_context_data(self, **kwargs):

        context = super().get_context_data(**kwargs)

        context["standard"] = models.Standard.objects.all() 

        return context

    

    def form_valid(self, form):
        staff = self.get_object()
        for field in ['image']:
            new_file = form.cleaned_data.get(field)
            old_file = getattr(staff, field)
            if new_file and old_file and new_file != old_file:
                old_path = os.path.join(settings.MEDIA_ROOT, str(old_file))
                if os.path.isfile(old_path):
                    os.remove(old_path)
        obj = form.save() 

        messages.success(self.request,"Testimonial Video Updated Successfully")

        return super().form_valid(form)

    

    def form_invalid(self, form):

        response = super().form_invalid(form)

        messages.error(self.request,"Error, Please try after sometime")

        return response

    

class TestimonialVideoDeleteView(SuperUserRequiredMixin,DeleteView):

    model = models.TestimonialVideo

    template_name = "adminapp/testimonialvideo_list.html"

    success_url = reverse_lazy("adminapp:testimonialvideo_list")

    

    def form_valid(self, form):
        event = self.get_object()
        for field in ['image']:
            file = getattr(event, field)
            if file:
                file_path = os.path.join(settings.MEDIA_ROOT, str(file))
                if os.path.isfile(file_path):
                    os.remove(file_path)
        messages.success(self.request,"Testimonial Video Deleted Successfully")

        return super().form_valid(form)



    def form_invalid(self, form):

        response = super().form_invalid(form)

        messages.error(self.request,"Error, Please try after sometime")

        return response



class TestimonialVideoDataTableAjaxView(SuperUserRequiredMixin,DataTableMixin,View):

    model = models.TestimonialVideo

    queryset = models.TestimonialVideo.objects.all().order_by('-id')

    

    def _get_actions(self, obj):

        """Get action buttons w/links."""

        return f'<a href="{obj.get_update_url()}" title="Edit" class="btn btn-primary btn-xs"><i class="fa fa-edit"></i></a> <a data-title="{obj}" title="Delete" onclick="showDeletemodal({obj.id})" data-bs-toggle="modal" class="btn btn-danger btn-xs btn-delete"><i class="fa fa-trash" style="color:white";></i></a>'

    def filter_queryset(self, qs):

        """Return the list of items for this view."""

        start_date = self.request.GET.get('start_date')

        end_date = self.request.GET.get('end_date')

        if self.search:

            return qs.filter(

                #  Q(state__icontains=self.search) |

                Q(name__icontains=self.search) |

                Q(video__icontains=self.search) 

            )

        if start_date and end_date:

            start_date = parse_date(start_date)

            end_date = parse_date(end_date)

            qs = qs.filter(created_at__gte=start_date, created_at__lte=end_date)

            return qs

        return qs

    def prepare_results(self, qs,start_index):

        data = []

        for index,o in enumerate(qs):

            global_index = start_index + index + 1

            data.append({

                'id': global_index,

                'date': o.created_at.date(),

                'name': o.name,

                'video': o.video if o.video else '',

                'image': o.image.url if o.image else '',

                'actions': self._get_actions(o)

            })

        return data

    def get(self, request, *args, **kwargs):

        start = int(request.GET.get('start', 0))  

        length = int(request.GET.get('length', 10))

        queryset = self.filter_queryset(self.queryset)

        paginator = Paginator(queryset, length)

        page_number = (start // length) + 1  

        paginated_queryset = paginator.get_page(page_number)

        data = self.prepare_results(paginated_queryset,start)

        response_data = {

            'draw': int(request.GET.get('draw', 0)),  

            'recordsTotal': queryset.count(),  

            'recordsFiltered': paginator.count,

            'data': data  

        }

        return JsonResponse(response_data)

    

# -------------------------------------------- BASIC_DETAILS CRUD ----------------------------------------------------------------------------------



class BasicDetailsCreateView(SuperUserRequiredMixin,CreateView):

    model = models.BasicDetails

    form_class = forms.BasicDetailsForm

    template_name = "adminapp/basicdetails_add.html"

    success_url = reverse_lazy("adminapp:basicdetails_list")



    def get_context_data(self, **kwargs):

        context = super().get_context_data(**kwargs)

        context["basicdetail"] = models.BasicDetails.objects.first()

        return context

    

    def form_valid(self, form):

        form

        messages.success(self.request,"Basic Details Added Successfully")

        return super().form_valid(form)

    

    def form_invalid(self, form):

        response = super().form_invalid(form)

        messages.error(self.request,"Error, Please try after sometime")

        return response



class BasicDetailsListView(SuperUserRequiredMixin,ListView):

    model = models.BasicDetails

    template_name = "adminapp/basicdetails_list.html"

    context_object_name = "basicdetail_data"

    

    def get_context_data(self, **kwargs):

        context = super().get_context_data(**kwargs)

        context["basicdetail"] = models.BasicDetails.objects.first()

        return context  

    

class BasicDetailsUpdateView(SuperUserRequiredMixin,UpdateView):

    model = models.BasicDetails

    form_class = forms.BasicDetailsForm

    template_name = "adminapp/basicdetails_update.html"

    success_url = reverse_lazy("adminapp:basicdetails_list")

    

    def get_context_data(self, **kwargs):

        context = super().get_context_data(**kwargs)

        context["basicdetail"] = models.BasicDetails.objects.first()

        return context

    

    def form_valid(self, form):

        obj = form.save() 

        messages.success(self.request,"Basic Details Updated Successfully")

        return super().form_valid(form)

    

    def form_invalid(self, form):

        response = super().form_invalid(form)

        print(form.errors)

        messages.error(self.request,"Error, Please try after sometime")

        return response

    

class BasicDetailsDeleteView(SuperUserRequiredMixin,DeleteView):

    model = models.BasicDetails

    template_name = "adminapp/basicdetails_list.html"

    success_url = reverse_lazy("adminapp:basicdetails_list")

    

    def form_valid(self, form):

        messages.success(self.request,"Basic Details Deleted Successfully")

        return super().form_valid(form)



    def form_invalid(self, form):

        response = super().form_invalid(form)

        messages.error(self.request,"Error, Please try after sometime")

        return response





# -------------------------------------------- BASIC_IMAGES CRUD ----------------------------------------------------------------------------------



class BasicImagesCreateView(SuperUserRequiredMixin,CreateView):

    model = models.BasicImages

    form_class = forms.BasicImagesForm

    template_name = "adminapp/basicimages_add.html"

    success_url = reverse_lazy("adminapp:basicimages_list")



    def get_context_data(self, **kwargs):

        context = super().get_context_data(**kwargs)

        # context[""] = 

        return context

    

    def form_valid(self, form):

        form

        messages.success(self.request,"Basic Images Added Successfully")

        return super().form_valid(form)

    

    def form_invalid(self, form):

        response = super().form_invalid(form)

        messages.error(self.request,"Error, Please try after sometime")

        return response



class BasicImagesListView(SuperUserRequiredMixin,ListView):

    model = models.BasicImages

    template_name = "adminapp/basicimages_list.html"

    context_object_name = "basicimages_data"

    

    def get_context_data(self, **kwargs):

        context = super().get_context_data(**kwargs)

        context["basicimages"] = models.BasicImages.objects.first()

        return context  

    

class BasicImagesUpdateView(SuperUserRequiredMixin,UpdateView):

    model = models.BasicImages

    form_class = forms.BasicImagesForm

    template_name = "adminapp/basicimages_update.html"

    success_url = reverse_lazy("adminapp:basicimages_list")

    

    def get_context_data(self, **kwargs):

        context = super().get_context_data(**kwargs)

        context["basicdetail"] = models.BasicDetails.objects.first()

        return context

    

    def form_valid(self, form):
        staff = self.get_object()
        for field in ['image1','image2','image3','image4','image5','image6']:
            new_file = form.cleaned_data.get(field)
            old_file = getattr(staff, field)
            if new_file and old_file and new_file != old_file:
                old_path = os.path.join(settings.MEDIA_ROOT, str(old_file))
                if os.path.isfile(old_path):
                    os.remove(old_path)
        obj = form.save() 

        messages.success(self.request,"Basic Images Updated Successfully")

        return super().form_valid(form)

    

    def form_invalid(self, form):

        response = super().form_invalid(form)

        messages.error(self.request,"Error, Please try after sometime")

        return response

    

class BasicImagesDeleteView(SuperUserRequiredMixin,DeleteView):

    model = models.BasicImages

    template_name = "adminapp/basicimages_list.html"

    success_url = reverse_lazy("adminapp:basicimages_list")

    

    def form_valid(self, form):
        event = self.get_object()
        for field in ['image1','image2','image3','image4','image5','image6']:
            file = getattr(event, field)
            if file:
                file_path = os.path.join(settings.MEDIA_ROOT, str(file))
                if os.path.isfile(file_path):
                    os.remove(file_path)
        messages.success(self.request,"Basic Images Deleted Successfully")

        return super().form_valid(form)



    def form_invalid(self, form):

        response = super().form_invalid(form)

        messages.error(self.request,"Error, Please try after sometime")

        return response







# -------------------------------------------- USER_ABOUT CRUD ----------------------------------------------------------------------------------

from app_modules.userapp import models as usermodel

from app_modules.userapp import forms as userforms



class UserAboutCreateView(SuperUserRequiredMixin,CreateView):

    model = usermodel.UserAbout

    form_class = userforms.UserAboutForm

    template_name = "adminapp/userabout_add.html"

    success_url = reverse_lazy("adminapp:userabout_list")



    def get_context_data(self, **kwargs):

        context = super().get_context_data(**kwargs)

        # context[""] = 

        return context

    

    def form_valid(self, form):

        form

        messages.success(self.request,"User About Added Successfully")

        return super().form_valid(form)

    

    def form_invalid(self, form):

        response = super().form_invalid(form)

        messages.error(self.request,"Error, Please try after sometime")

        return response



class UserAboutListView(SuperUserRequiredMixin,ListView):

    model = usermodel.UserAbout

    template_name = "adminapp/userabout_list.html"

    context_object_name = "userabout_data"

    

    def get_context_data(self, **kwargs):

        context = super().get_context_data(**kwargs)

        context["userabout_data"] = usermodel.UserAbout.objects.first()

        return context  

    

class UserAboutUpdateView(SuperUserRequiredMixin,UpdateView):

    model = usermodel.UserAbout

    form_class = userforms.UserAboutForm

    template_name = "adminapp/userabout_update.html"

    success_url = reverse_lazy("adminapp:userabout_list")

    

    def get_context_data(self, **kwargs):

        context = super().get_context_data(**kwargs)

        context["userabout_data"] = usermodel.UserAbout.objects.first()

        return context

    

    def form_valid(self, form):

        obj = form.save() 

        messages.success(self.request,"User About Updated Successfully")

        return super().form_valid(form)

    

    def form_invalid(self, form):

        response = super().form_invalid(form)

        messages.error(self.request,"Error, Please try after sometime")

        return response

    

class UserAboutDeleteView(SuperUserRequiredMixin,DeleteView):

    model = usermodel.UserAbout

    template_name = "adminapp/userabout_list.html"

    success_url = reverse_lazy("adminapp:userabout_list")

    

    def form_valid(self, form):

        messages.success(self.request,"User About Deleted Successfully")

        return super().form_valid(form)



    def form_invalid(self, form):

        response = super().form_invalid(form)

        messages.error(self.request,"Error, Please try after sometime")

        return response





# ----------------------------------------------------------------- ABOUT_PARAMETER CRUD ----------------------------------------------------------------------------------



class AboutParameterCreateView(SuperUserRequiredMixin,CreateView):

    model = usermodel.AboutParameter

    form_class = userforms.AboutParameterForm

    template_name = "adminapp/aboutparameter_add.html"

    success_url = reverse_lazy("adminapp:aboutparameter_list")

    

    def get_context_data(self, **kwargs):

        context = super().get_context_data(**kwargs)

        context["standard"] = models.Standard.objects.all() 

        return context



    def form_valid(self, form):

        obj = form.save()

        messages.success(self.request,"About Parameter Added Successfully")

        return super().form_valid(form)

    

    def form_invalid(self, form):

        response = super().form_invalid(form)

        messages.error(self.request,"Error, Please try after sometime")

        return response

    

class AboutParameterListView(SuperUserRequiredMixin,ListView):

    model = usermodel.AboutParameter

    template_name = "adminapp/aboutparameter_list.html"

    context_object_name = "aboutparameter_data"

    

    def get_queryset(self):

        qs = super().get_queryset()

        qs = self.model.objects.order_by('-id')

        return qs

    

class AboutParameterUpdateView(SuperUserRequiredMixin,UpdateView):

    model = usermodel.AboutParameter

    form_class = userforms.AboutParameterForm

    template_name = "adminapp/aboutparameter_update.html"

    success_url = reverse_lazy("adminapp:aboutparameter_list")

    

    def get_context_data(self, **kwargs):

        context = super().get_context_data(**kwargs)

        context["standard"] = models.Standard.objects.all() 

        return context

    

    def form_valid(self, form):

        obj = form.save() 

        messages.success(self.request,"About Parameter Updated Successfully")

        return super().form_valid(form)

    

    def form_invalid(self, form):

        response = super().form_invalid(form)

        messages.error(self.request,"Error, Please try after sometime")

        return response

    

class AboutParameterDeleteView(SuperUserRequiredMixin,DeleteView):

    model = usermodel.AboutParameter

    template_name = "adminapp/aboutparameter_list.html"

    success_url = reverse_lazy("adminapp:aboutparameter_list")

    

    def form_valid(self, form):

        messages.success(self.request,"About Parameter Deleted Successfully")

        return super().form_valid(form)



    def form_invalid(self, form):

        response = super().form_invalid(form)

        messages.error(self.request,"Error, Please try after sometime")

        return response



class AboutParameterDataTableAjaxView(SuperUserRequiredMixin,DataTableMixin,View):

    model = usermodel.AboutParameter

    queryset = usermodel.AboutParameter.objects.all().order_by('-id')

    

    def _get_actions(self, obj):

        """Get action buttons w/links."""

        return f'<a href="{obj.get_update_url()}" title="Edit" class="btn btn-primary btn-xs"><i class="fa fa-edit"></i></a> <a data-title="{obj}" title="Delete" onclick="showDeletemodal({obj.id})" data-bs-toggle="modal" class="btn btn-danger btn-xs btn-delete"><i class="fa fa-trash" style="color:white";></i></a>'

    def filter_queryset(self, qs):

        """Return the list of items for this view."""

        start_date = self.request.GET.get('start_date')

        end_date = self.request.GET.get('end_date')

        if self.search:

            return qs.filter(

                #  Q(state__icontains=self.search) |

                Q(name__icontains=self.search) 

            )

        if start_date and end_date:

            start_date = parse_date(start_date)

            end_date = parse_date(end_date)

            qs = qs.filter(created_at__gte=start_date, created_at__lte=end_date)

            return qs

        return qs

    def prepare_results(self, qs,start_index):

        data = []

        for index,o in enumerate(qs):

            global_index = start_index + index + 1

            data.append({

                'id': global_index,

                'name': o.name,

                'actions': self._get_actions(o)

            })

        return data

    def get(self, request, *args, **kwargs):

        start = int(request.GET.get('start', 0))  

        length = int(request.GET.get('length', 10))

        queryset = self.filter_queryset(self.queryset)

        paginator = Paginator(queryset, length)

        page_number = (start // length) + 1  

        paginated_queryset = paginator.get_page(page_number)

        data = self.prepare_results(paginated_queryset,start)

        response_data = {

            'draw': int(request.GET.get('draw', 0)),  

            'recordsTotal': queryset.count(),  

            'recordsFiltered': paginator.count,

            'data': data  

        }

        return JsonResponse(response_data)

    

# ----------------------------------------------------------------- USER_WE_DO CRUD ----------------------------------------------------------------------------------



class UserWeDoCreateView(SuperUserRequiredMixin,CreateView):

    model = usermodel.UserWeDo

    form_class = userforms.UserWeDoForm

    template_name = "adminapp/userwedo_add.html"

    success_url = reverse_lazy("adminapp:userwedo_list")

    

    def get_context_data(self, **kwargs):

        context = super().get_context_data(**kwargs)

        context["standard"] = models.Standard.objects.all() 

        return context



    def form_valid(self, form):

        obj = form.save()

        messages.success(self.request,"User We Do Added Successfully")

        return super().form_valid(form)

    

    def form_invalid(self, form):

        response = super().form_invalid(form)

        messages.error(self.request,"Error, Please try after sometime")

        return response

    

class UserWeDoListView(SuperUserRequiredMixin,ListView):

    model = usermodel.UserWeDo

    template_name = "adminapp/userwedo_list.html"

    context_object_name = "userwedo_data"

    

    def get_queryset(self):

        qs = super().get_queryset()

        qs = self.model.objects.order_by('-id')

        return qs

    

class UserWeDoUpdateView(SuperUserRequiredMixin,UpdateView):

    model = usermodel.UserWeDo

    form_class = userforms.UserWeDoForm

    template_name = "adminapp/userwedo_update.html"

    success_url = reverse_lazy("adminapp:userwedo_list")

    

    def get_context_data(self, **kwargs):

        context = super().get_context_data(**kwargs)

        context["standard"] = models.Standard.objects.all() 

        return context

    

    def form_valid(self, form):

        obj = form.save() 

        messages.success(self.request,"User We Do Updated Successfully")

        return super().form_valid(form)

    

    def form_invalid(self, form):

        response = super().form_invalid(form)

        messages.error(self.request,"Error, Please try after sometime")

        return response

    

class UserWeDoDeleteView(SuperUserRequiredMixin,DeleteView):

    model = usermodel.UserWeDo

    template_name = "adminapp/userwedo_list.html"

    success_url = reverse_lazy("adminapp:userwedo_list")

    

    def form_valid(self, form):

        messages.success(self.request,"User We Do Deleted Successfully")

        return super().form_valid(form)



    def form_invalid(self, form):

        response = super().form_invalid(form)

        messages.error(self.request,"Error, Please try after sometime")

        return response



class UserWeDoDataTableAjaxView(SuperUserRequiredMixin,DataTableMixin,View):

    model = usermodel.UserWeDo

    queryset = usermodel.UserWeDo.objects.all().order_by('-id')

    

    def _get_actions(self, obj):

        """Get action buttons w/links."""

        return f'<a href="{obj.get_update_url()}" title="Edit" class="btn btn-primary btn-xs"><i class="fa fa-edit"></i></a> <a data-title="{obj}" title="Delete" onclick="showDeletemodal({obj.id})" data-bs-toggle="modal" class="btn btn-danger btn-xs btn-delete"><i class="fa fa-trash" style="color:white";></i></a>'

    def filter_queryset(self, qs):

        """Return the list of items for this view."""

        start_date = self.request.GET.get('start_date')

        end_date = self.request.GET.get('end_date')

        if self.search:

            return qs.filter(

                #  Q(state__icontains=self.search) |

                Q(name__icontains=self.search) 

            )

        if start_date and end_date:

            start_date = parse_date(start_date)

            end_date = parse_date(end_date)

            qs = qs.filter(created_at__gte=start_date, created_at__lte=end_date)

            return qs

        return qs

    def prepare_results(self, qs,start_index):

        data = []

        for index,o in enumerate(qs):

            global_index = start_index + index + 1

            data.append({

                'id': global_index,

                'name': o.name,

                'actions': self._get_actions(o)

            })

        return data

    def get(self, request, *args, **kwargs):

        start = int(request.GET.get('start', 0))  

        length = int(request.GET.get('length', 10))

        queryset = self.filter_queryset(self.queryset)

        paginator = Paginator(queryset, length)

        page_number = (start // length) + 1  

        paginated_queryset = paginator.get_page(page_number)

        data = self.prepare_results(paginated_queryset,start)

        response_data = {

            'draw': int(request.GET.get('draw', 0)),  

            'recordsTotal': queryset.count(),  

            'recordsFiltered': paginator.count,

            'data': data  

        }

        return JsonResponse(response_data)

    

# ----------------------------------------------------------------- WHY_CHOOSE_US CRUD ----------------------------------------------------------------------------------



class WhyChooseUsCreateView(SuperUserRequiredMixin,CreateView):

    model = usermodel.WhyChooseUs

    form_class = userforms.WhyChooseUsForm

    template_name = "adminapp/whychooseus_add.html"

    success_url = reverse_lazy("adminapp:whychooseus_list")

    

    def get_context_data(self, **kwargs):

        context = super().get_context_data(**kwargs)

        context["standard"] = models.Standard.objects.all() 

        return context



    def form_valid(self, form):

        obj = form.save()

        messages.success(self.request,"Why Choose Us Added Successfully")

        return super().form_valid(form)

    

    def form_invalid(self, form):

        response = super().form_invalid(form)

        messages.error(self.request,"Error, Please try after sometime")

        return response

    

class WhyChooseUsListView(SuperUserRequiredMixin,ListView):

    model = usermodel.WhyChooseUs

    template_name = "adminapp/whychooseus_list.html"

    context_object_name = "whychooseus_data"

    

    def get_queryset(self):

        qs = super().get_queryset()

        qs = self.model.objects.order_by('-id')

        return qs

    

class WhyChooseUsUpdateView(SuperUserRequiredMixin,UpdateView):

    model = usermodel.WhyChooseUs

    form_class = userforms.WhyChooseUsForm

    template_name = "adminapp/whychooseus_update.html"

    success_url = reverse_lazy("adminapp:whychooseus_list")

    

    def get_context_data(self, **kwargs):

        context = super().get_context_data(**kwargs)

        context["standard"] = models.Standard.objects.all() 

        return context

    

    def form_valid(self, form):

        obj = form.save() 

        messages.success(self.request,"Why Choose Us Updated Successfully")

        return super().form_valid(form)

    

    def form_invalid(self, form):

        response = super().form_invalid(form)

        messages.error(self.request,"Error, Please try after sometime")

        return response

    

class WhyChooseUsDeleteView(SuperUserRequiredMixin,DeleteView):

    model = usermodel.WhyChooseUs

    template_name = "adminapp/whychooseus_list.html"

    success_url = reverse_lazy("adminapp:whychooseus_list")

    

    def form_valid(self, form):

        messages.success(self.request,"Why Choose Us Deleted Successfully")

        return super().form_valid(form)



    def form_invalid(self, form):

        response = super().form_invalid(form)

        messages.error(self.request,"Error, Please try after sometime")

        return response



class WhyChooseUsDataTableAjaxView(SuperUserRequiredMixin,DataTableMixin,View):

    model = usermodel.WhyChooseUs

    queryset = usermodel.WhyChooseUs.objects.all().order_by('-id')

    

    def _get_actions(self, obj):

        """Get action buttons w/links."""

        return f'<a href="{obj.get_update_url()}" title="Edit" class="btn btn-primary btn-xs"><i class="fa fa-edit"></i></a> <a data-title="{obj}" title="Delete" onclick="showDeletemodal({obj.id})" data-bs-toggle="modal" class="btn btn-danger btn-xs btn-delete"><i class="fa fa-trash" style="color:white";></i></a>'

    def filter_queryset(self, qs):

        """Return the list of items for this view."""

        start_date = self.request.GET.get('start_date')

        end_date = self.request.GET.get('end_date')

        if self.search:

            return qs.filter(

                #  Q(state__icontains=self.search) |

                Q(title__icontains=self.search) |

                Q(description__icontains=self.search) 

            )

        if start_date and end_date:

            start_date = parse_date(start_date)

            end_date = parse_date(end_date)

            qs = qs.filter(created_at__gte=start_date, created_at__lte=end_date)

            return qs

        return qs

    def prepare_results(self, qs,start_index):

        data = []

        for index,o in enumerate(qs):

            global_index = start_index + index + 1

            data.append({

                'id': global_index,

                'title': o.title,

                'description': o.description,

                'actions': self._get_actions(o)

            })

        return data

    def get(self, request, *args, **kwargs):

        start = int(request.GET.get('start', 0))  

        length = int(request.GET.get('length', 10))

        queryset = self.filter_queryset(self.queryset)

        paginator = Paginator(queryset, length)

        page_number = (start // length) + 1  

        paginated_queryset = paginator.get_page(page_number)

        data = self.prepare_results(paginated_queryset,start)

        response_data = {

            'draw': int(request.GET.get('draw', 0)),  

            'recordsTotal': queryset.count(),  

            'recordsFiltered': paginator.count,

            'data': data  

        }

        return JsonResponse(response_data)

    

# ----------------------------------------------- FOUNDATIONAL_SKILLS CRUD ----------------------------------------------------------------------------------



class FoundationalSkillsCreateView(SuperUserRequiredMixin,CreateView):

    model = usermodel.FoundationalSkills

    form_class = userforms.FoundationalSkillsForm

    template_name = "adminapp/foundationalskills_add.html"

    success_url = reverse_lazy("adminapp:foundationalskills_list")

    

    def get_context_data(self, **kwargs):

        context = super().get_context_data(**kwargs)

        context["standard"] = models.Standard.objects.all() 

        return context



    def form_valid(self, form):

        obj = form.save()

        messages.success(self.request,"Foundational Skills Added Successfully")

        return super().form_valid(form)

    

    def form_invalid(self, form):

        response = super().form_invalid(form)

        messages.error(self.request,"Error, Please try after sometime")

        return response

    

class FoundationalSkillsListView(SuperUserRequiredMixin,ListView):

    model = usermodel.FoundationalSkills

    template_name = "adminapp/foundationalskills_list.html"

    context_object_name = "foundationalskills_data"

    

    def get_queryset(self):

        qs = super().get_queryset()

        qs = self.model.objects.order_by('-id')

        return qs

    

class FoundationalSkillsUpdateView(SuperUserRequiredMixin,UpdateView):

    model = usermodel.FoundationalSkills

    form_class = userforms.FoundationalSkillsForm

    template_name = "adminapp/foundationalskills_update.html"

    success_url = reverse_lazy("adminapp:foundationalskills_list")

    

    def get_context_data(self, **kwargs):

        context = super().get_context_data(**kwargs)

        context["standard"] = models.Standard.objects.all() 

        return context

    

    def form_valid(self, form):

        obj = form.save() 

        messages.success(self.request,"Foundational Skills Updated Successfully")

        return super().form_valid(form)

    

    def form_invalid(self, form):

        response = super().form_invalid(form)

        messages.error(self.request,"Error, Please try after sometime")

        return response

    

class FoundationalSkillsDeleteView(SuperUserRequiredMixin,DeleteView):

    model = usermodel.FoundationalSkills

    template_name = "adminapp/foundationalskills_list.html"

    success_url = reverse_lazy("adminapp:foundationalskills_list")

    

    def form_valid(self, form):

        messages.success(self.request,"Foundational Skills Deleted Successfully")

        return super().form_valid(form)



    def form_invalid(self, form):

        response = super().form_invalid(form)

        messages.error(self.request,"Error, Please try after sometime")

        return response



class FoundationalSkillsDataTableAjaxView(SuperUserRequiredMixin,DataTableMixin,View):

    model = usermodel.FoundationalSkills

    queryset = usermodel.FoundationalSkills.objects.all().order_by('-id')

    

    def _get_actions(self, obj):

        """Get action buttons w/links."""

        return f'<a href="{obj.get_update_url()}" title="Edit" class="btn btn-primary btn-xs"><i class="fa fa-edit"></i></a> <a data-title="{obj}" title="Delete" onclick="showDeletemodal({obj.id})" data-bs-toggle="modal" class="btn btn-danger btn-xs btn-delete"><i class="fa fa-trash" style="color:white";></i></a>'

    def filter_queryset(self, qs):

        """Return the list of items for this view."""

        start_date = self.request.GET.get('start_date')

        end_date = self.request.GET.get('end_date')

        if self.search:

            return qs.filter(

                #  Q(state__icontains=self.search) |

                Q(text__icontains=self.search) 

            )

        if start_date and end_date:

            start_date = parse_date(start_date)

            end_date = parse_date(end_date)

            qs = qs.filter(created_at__gte=start_date, created_at__lte=end_date)

            return qs

        return qs

    def prepare_results(self, qs,start_index):

        data = []

        for index,o in enumerate(qs):

            global_index = start_index + index + 1

            data.append({

                'id': global_index,

                'text': o.text,

                'actions': self._get_actions(o)

            })

        return data

    def get(self, request, *args, **kwargs):

        start = int(request.GET.get('start', 0))  

        length = int(request.GET.get('length', 10))

        queryset = self.filter_queryset(self.queryset)

        paginator = Paginator(queryset, length)

        page_number = (start // length) + 1  

        paginated_queryset = paginator.get_page(page_number)

        data = self.prepare_results(paginated_queryset,start)

        response_data = {

            'draw': int(request.GET.get('draw', 0)),  

            'recordsTotal': queryset.count(),  

            'recordsFiltered': paginator.count,

            'data': data  

        }

        return JsonResponse(response_data)

    

# ----------------------------------------------- CLASS_TIMING CRUD ----------------------------------------------------------------------------------



class ClassTimingCreateView(SuperUserRequiredMixin,CreateView):

    model = usermodel.ClassTiming

    form_class = userforms.ClassTimingForm

    template_name = "adminapp/classtiming_add.html"

    success_url = reverse_lazy("adminapp:classtiming_list")

    

    def get_context_data(self, **kwargs):

        context = super().get_context_data(**kwargs)

        context["standard"] = models.Standard.objects.all() 

        return context



    def form_valid(self, form):

        obj = form.save()

        messages.success(self.request,"Class Timing Added Successfully")

        return super().form_valid(form)

    

    def form_invalid(self, form):

        response = super().form_invalid(form)

        messages.error(self.request,"Error, Please try after sometime")

        return response

    

class ClassTimingListView(SuperUserRequiredMixin,ListView):

    model = usermodel.ClassTiming

    template_name = "adminapp/classtiming_list.html"

    context_object_name = "classtiming_data"

    

    def get_queryset(self):

        qs = super().get_queryset()

        qs = self.model.objects.order_by('-id')

        return qs

    

class ClassTimingUpdateView(SuperUserRequiredMixin,UpdateView):

    model = usermodel.ClassTiming

    form_class = userforms.ClassTimingForm

    template_name = "adminapp/classtiming_update.html"

    success_url = reverse_lazy("adminapp:classtiming_list")

    

    def get_context_data(self, **kwargs):

        context = super().get_context_data(**kwargs)

        context["standard"] = models.Standard.objects.all() 

        return context

    

    def form_valid(self, form):

        obj = form.save() 

        messages.success(self.request,"Class Timing Updated Successfully")

        return super().form_valid(form)

    

    def form_invalid(self, form):

        response = super().form_invalid(form)

        messages.error(self.request,"Error, Please try after sometime")

        return response

    

class ClassTimingDeleteView(SuperUserRequiredMixin,DeleteView):

    model = usermodel.ClassTiming

    template_name = "adminapp/classtiming_list.html"

    success_url = reverse_lazy("adminapp:classtiming_list")

    

    def form_valid(self, form):

        messages.success(self.request,"Class Timing Deleted Successfully")

        return super().form_valid(form)



    def form_invalid(self, form):

        response = super().form_invalid(form)

        messages.error(self.request,"Error, Please try after sometime")

        return response



class ClassTimingDataTableAjaxView(SuperUserRequiredMixin,DataTableMixin,View):

    model = usermodel.ClassTiming

    queryset = usermodel.ClassTiming.objects.all().order_by('-id')

    

    def _get_actions(self, obj):

        """Get action buttons w/links."""

        return f'<a href="{obj.get_update_url()}" title="Edit" class="btn btn-primary btn-xs"><i class="fa fa-edit"></i></a> <a data-title="{obj}" title="Delete" onclick="showDeletemodal({obj.id})" data-bs-toggle="modal" class="btn btn-danger btn-xs btn-delete"><i class="fa fa-trash" style="color:white";></i></a>'

    def filter_queryset(self, qs):

        """Return the list of items for this view."""

        start_date = self.request.GET.get('start_date')

        end_date = self.request.GET.get('end_date')

        if self.search:

            return qs.filter(

                #  Q(state__icontains=self.search) |

                Q(day__icontains=self.search) 

            )

        if start_date and end_date:

            start_date = parse_date(start_date)

            end_date = parse_date(end_date)

            qs = qs.filter(created_at__gte=start_date, created_at__lte=end_date)

            return qs

        return qs

    def prepare_results(self, qs,start_index):

        data = []

        for index,o in enumerate(qs):

            global_index = start_index + index + 1

            data.append({

                'id': global_index,

                'day': o.day if o.day else '',

                'start_time': o.start_time if o.start_time else '',

                'end_time': o.end_time if o.end_time else '',

                'actions': self._get_actions(o)

            })

        return data

    def get(self, request, *args, **kwargs):

        start = int(request.GET.get('start', 0))  

        length = int(request.GET.get('length', 10))

        queryset = self.filter_queryset(self.queryset)

        paginator = Paginator(queryset, length)

        page_number = (start // length) + 1  

        paginated_queryset = paginator.get_page(page_number)

        data = self.prepare_results(paginated_queryset,start)

        response_data = {

            'draw': int(request.GET.get('draw', 0)),  

            'recordsTotal': queryset.count(),  

            'recordsFiltered': paginator.count,

            'data': data  

        }

        return JsonResponse(response_data)

    

# ----------------------------------------------- SERVICES CRUD ----------------------------------------------------------------------------------



class ServicesCreateView(SuperUserRequiredMixin,CreateView):

    model = usermodel.Services

    form_class = userforms.ServicesForm

    template_name = "adminapp/services_add.html"

    success_url = reverse_lazy("adminapp:services_list")

    

    def get_context_data(self, **kwargs):

        context = super().get_context_data(**kwargs)

        context["standard"] = models.Standard.objects.all() 

        return context



    def form_valid(self, form):

        obj = form.save()

        messages.success(self.request,"Services Added Successfully")

        return super().form_valid(form)

    

    def form_invalid(self, form):

        response = super().form_invalid(form)

        messages.error(self.request,"Error, Please try after sometime")

        return response

    

class ServicesListView(SuperUserRequiredMixin,ListView):

    model = usermodel.Services

    template_name = "adminapp/services_list.html"

    context_object_name = "services_data"

    

    def get_queryset(self):

        qs = super().get_queryset()

        qs = self.model.objects.order_by('-id')

        return qs

    

class ServicesUpdateView(SuperUserRequiredMixin,UpdateView):

    model = usermodel.Services

    form_class = userforms.ServicesForm

    template_name = "adminapp/services_update.html"

    success_url = reverse_lazy("adminapp:services_list")

    

    def get_context_data(self, **kwargs):

        context = super().get_context_data(**kwargs)

        context["standard"] = models.Standard.objects.all() 

        return context

    

    def form_valid(self, form):

        obj = form.save() 

        messages.success(self.request,"Services Updated Successfully")

        return super().form_valid(form)

    

    def form_invalid(self, form):

        response = super().form_invalid(form)

        messages.error(self.request,"Error, Please try after sometime")

        return response

    

class ServicesDeleteView(SuperUserRequiredMixin,DeleteView):

    model = usermodel.Services

    template_name = "adminapp/services_list.html"

    success_url = reverse_lazy("adminapp:services_list")

    

    def form_valid(self, form):

        messages.success(self.request,"Services Deleted Successfully")

        return super().form_valid(form)



    def form_invalid(self, form):

        response = super().form_invalid(form)

        messages.error(self.request,"Error, Please try after sometime")

        return response



class ServicesDataTableAjaxView(SuperUserRequiredMixin,DataTableMixin,View):

    model = usermodel.Services

    queryset = usermodel.Services.objects.all().order_by('-id')

    

    def _get_actions(self, obj):

        """Get action buttons w/links."""

        return f'<a href="{obj.get_update_url()}" title="Edit" class="btn btn-primary btn-xs"><i class="fa fa-edit"></i></a> <a data-title="{obj}" title="Delete" onclick="showDeletemodal({obj.id})" data-bs-toggle="modal" class="btn btn-danger btn-xs btn-delete"><i class="fa fa-trash" style="color:white";></i></a>'

    def filter_queryset(self, qs):

        """Return the list of items for this view."""

        start_date = self.request.GET.get('start_date')

        end_date = self.request.GET.get('end_date')

        if self.search:

            return qs.filter(

                #  Q(state__icontains=self.search) |

                Q(title__icontains=self.search) |

                Q(description__icontains=self.search) 

            )

        if start_date and end_date:

            start_date = parse_date(start_date)

            end_date = parse_date(end_date)

            qs = qs.filter(created_at__gte=start_date, created_at__lte=end_date)

            return qs

        return qs

    def prepare_results(self, qs,start_index):

        data = []

        for index,o in enumerate(qs):

            global_index = start_index + index + 1

            data.append({

                'id': global_index,

                'title': o.title,

                'description': o.description,

                'icon': o.icon,

                'actions': self._get_actions(o)

            })

        return data

    def get(self, request, *args, **kwargs):

        start = int(request.GET.get('start', 0))  

        length = int(request.GET.get('length', 10))

        queryset = self.filter_queryset(self.queryset)

        paginator = Paginator(queryset, length)

        page_number = (start // length) + 1  

        paginated_queryset = paginator.get_page(page_number)

        data = self.prepare_results(paginated_queryset,start)

        response_data = {

            'draw': int(request.GET.get('draw', 0)),  

            'recordsTotal': queryset.count(),  

            'recordsFiltered': paginator.count,

            'data': data  

        }

        return JsonResponse(response_data)



# ----------------------------------------------- FOUNDERS CRUD ----------------------------------------------------------------------------------



class FoundersCreateView(SuperUserRequiredMixin,CreateView):

    model = usermodel.Founders

    form_class = userforms.FoundersForm

    template_name = "adminapp/founders_add.html"

    success_url = reverse_lazy("adminapp:founders_list")

    

    def get_context_data(self, **kwargs):

        context = super().get_context_data(**kwargs)

        context["standard"] = models.Standard.objects.all() 

        return context



    def form_valid(self, form):

        obj = form.save()

        messages.success(self.request,"Founders Added Successfully")

        return super().form_valid(form)

    

    def form_invalid(self, form):

        response = super().form_invalid(form)

        messages.error(self.request,"Error, Please try after sometime")

        return response

    

class FoundersListView(SuperUserRequiredMixin,ListView):

    model = usermodel.Founders

    template_name = "adminapp/founders_list.html"

    context_object_name = "founders_data"

    

    def get_queryset(self):

        qs = super().get_queryset()

        qs = self.model.objects.order_by('-id')

        return qs

    

class FoundersUpdateView(SuperUserRequiredMixin,UpdateView):

    model = usermodel.Founders

    form_class = userforms.FoundersForm

    template_name = "adminapp/founders_update.html"

    success_url = reverse_lazy("adminapp:founders_list")

    

    def get_context_data(self, **kwargs):

        context = super().get_context_data(**kwargs)

        context["standard"] = models.Standard.objects.all() 

        return context

    

    def form_valid(self, form):

        obj = form.save() 

        messages.success(self.request,"Founders Updated Successfully")

        return super().form_valid(form)

    

    def form_invalid(self, form):

        response = super().form_invalid(form)

        messages.error(self.request,"Error, Please try after sometime")

        return response

    

class FoundersDeleteView(SuperUserRequiredMixin,DeleteView):

    model = usermodel.Founders

    template_name = "adminapp/founders_list.html"

    success_url = reverse_lazy("adminapp:founders_list")

    

    def form_valid(self, form):

        messages.success(self.request,"Founders Deleted Successfully")

        return super().form_valid(form)



    def form_invalid(self, form):

        response = super().form_invalid(form)

        messages.error(self.request,"Error, Please try after sometime")

        return response



class FoundersDataTableAjaxView(SuperUserRequiredMixin,DataTableMixin,View):

    model = usermodel.Founders

    queryset = usermodel.Founders.objects.all().order_by('-id')

    

    def _get_actions(self, obj):

        """Get action buttons w/links."""

        return f'<a href="{obj.get_update_url()}" title="Edit" class="btn btn-primary btn-xs"><i class="fa fa-edit"></i></a> <a data-title="{obj}" title="Delete" onclick="showDeletemodal({obj.id})" data-bs-toggle="modal" class="btn btn-danger btn-xs btn-delete"><i class="fa fa-trash" style="color:white";></i></a>'

    def filter_queryset(self, qs):

        """Return the list of items for this view."""

        start_date = self.request.GET.get('start_date')

        end_date = self.request.GET.get('end_date')

        if self.search:

            return qs.filter(

                #  Q(state__icontains=self.search) |

                Q(name__icontains=self.search) |

                Q(education__icontains=self.search) |

                Q(description__icontains=self.search) 

            )

        if start_date and end_date:

            start_date = parse_date(start_date)

            end_date = parse_date(end_date)

            qs = qs.filter(created_at__gte=start_date, created_at__lte=end_date)

            return qs

        return qs

    def prepare_results(self, qs,start_index):

        data = []

        for index,o in enumerate(qs):

            global_index = start_index + index + 1

            data.append({

                'id': global_index,

                'name': o.name,

                'education': o.education,

                'description': o.description,

                'image': o.image.url if o.image else '',

                'actions': self._get_actions(o)

            })

        return data

    def get(self, request, *args, **kwargs):

        start = int(request.GET.get('start', 0))  

        length = int(request.GET.get('length', 10))

        queryset = self.filter_queryset(self.queryset)

        paginator = Paginator(queryset, length)

        page_number = (start // length) + 1  

        paginated_queryset = paginator.get_page(page_number)

        data = self.prepare_results(paginated_queryset,start)

        response_data = {

            'draw': int(request.GET.get('draw', 0)),  

            'recordsTotal': queryset.count(),  

            'recordsFiltered': paginator.count,

            'data': data  

        }

        return JsonResponse(response_data)


# ----------------------------------------------- PROGRAMS CRUD ----------------------------------------------------------------------------------

class ProgramsCreateView(SuperUserRequiredMixin,CreateView):
    model = usermodel.Programs
    form_class = userforms.ProgramsForm
    template_name = "adminapp/programs_add.html"
    success_url = reverse_lazy("adminapp:programs_list")
    
    def form_valid(self, form):
        obj = form.save()
        messages.success(self.request,"Programs Added Successfully")
        return super().form_valid(form)
    
    def form_invalid(self, form):
        response = super().form_invalid(form)
        messages.error(self.request,"Error, Please try after sometime")
        return response
    
class ProgramsListView(SuperUserRequiredMixin,ListView):
    model = usermodel.Programs
    template_name = "adminapp/programs_list.html"
    context_object_name = "programs_data"
    
    def get_queryset(self):
        qs = super().get_queryset()
        qs = self.model.objects.order_by('-id')
        return qs
    
class ProgramsUpdateView(SuperUserRequiredMixin,UpdateView):
    model = usermodel.Programs
    form_class = userforms.ProgramsForm
    template_name = "adminapp/programs_update.html"
    success_url = reverse_lazy("adminapp:programs_list")
    
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["standard"] = models.Standard.objects.all() 
        return context
    
    def form_valid(self, form):
        obj = form.save() 
        messages.success(self.request,"Programs Updated Successfully")
        return super().form_valid(form)
    
    def form_invalid(self, form):
        response = super().form_invalid(form)
        messages.error(self.request,"Error, Please try after sometime")
        return response
    
class ProgramsDeleteView(SuperUserRequiredMixin,DeleteView):
    model = usermodel.Programs
    template_name = "adminapp/programs_list.html"
    success_url = reverse_lazy("adminapp:programs_list")
    
    def form_valid(self, form):
        messages.success(self.request,"Founders Deleted Successfully")
        return super().form_valid(form)

    def form_invalid(self, form):
        response = super().form_invalid(form)
        messages.error(self.request,"Error, Please try after sometime")
        return response

class ProgramsDataTableAjaxView(SuperUserRequiredMixin,DataTableMixin,View):
    model = usermodel.Programs
    queryset = usermodel.Programs.objects.all().order_by('-id')
    
    def _get_actions(self, obj):
        """Get action buttons w/links."""
        return f'<a href="{obj.get_update_url()}" title="Edit" class="btn btn-primary btn-xs"><i class="fa fa-edit"></i></a> <a data-title="{obj}" title="Delete" onclick="showDeletemodal({obj.id})" data-bs-toggle="modal" class="btn btn-danger btn-xs btn-delete"><i class="fa fa-trash" style="color:white";></i></a>'
    def filter_queryset(self, qs):
        """Return the list of items for this view."""
        start_date = self.request.GET.get('start_date')
        end_date = self.request.GET.get('end_date')
        if self.search:
            return qs.filter(
                #  Q(state__icontains=self.search) |
                Q(name__icontains=self.search) |
                Q(description__icontains=self.search) 
            )
        if start_date and end_date:
            start_date = parse_date(start_date)
            end_date = parse_date(end_date)
            qs = qs.filter(created_at__gte=start_date, created_at__lte=end_date)
            return qs
        return qs
    def prepare_results(self, qs,start_index):
        data = []
        for index,o in enumerate(qs):
            global_index = start_index + index + 1
            data.append({
                'id': global_index,
                'name': o.name,
                'description': o.description,
                'image': o.image.url if o.image else '',
                'actions': self._get_actions(o)
            })
        return data
    def get(self, request, *args, **kwargs):
        start = int(request.GET.get('start', 0))  
        length = int(request.GET.get('length', 10))
        queryset = self.filter_queryset(self.queryset)
        paginator = Paginator(queryset, length)
        page_number = (start // length) + 1  
        paginated_queryset = paginator.get_page(page_number)
        data = self.prepare_results(paginated_queryset,start)
        response_data = {
            'draw': int(request.GET.get('draw', 0)),  
            'recordsTotal': queryset.count(),  
            'recordsFiltered': paginator.count,
            'data': data  
        }
        return JsonResponse(response_data)




from xhtml2pdf import pisa

# import weasyprint



class GenerateReceiptView(TemplateView):

    template_name = "adminapp/generate_receipt.html"

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["students"] = models.Student.objects.filter(is_registered=True) 
        print(f' ==> [Line 11261]: \033[38;2;99;216;214m[context]\033[0m({type(context).__name__}) = \033[38;2;87;84;231m{context}\033[0m')
        return context

    def post(self,request):

        print("first view...................")

        number = request.POST.get('number')

        date = request.POST.get('date')

        received_from = request.POST.get('received_from')

        gr_number = request.POST.get('gr_number')

        class_name = request.POST.get('class')

        cheque_number = request.POST.get('cheque_number')

        bank = request.POST.get('bank')

        admission_fee = request.POST.get('admission_fee')

        caution_fee = request.POST.get('caution_fee')

        stationary_fee = request.POST.get('stationary_fee')

        tution_fee = request.POST.get('tution_fee')

        camp_fee = request.POST.get('camp_fee') 

        sports_fee = request.POST.get('sports_fee') 

        function_fee = request.POST.get('function_fee')

        transport_fee = request.POST.get('transport_fee')

        lunch_fee = request.POST.get('lunch_fee')

        other_fee = request.POST.get('other_fee')

        

        total = float(admission_fee or 0) + float(caution_fee or 0) + float(stationary_fee or 0) + float(tution_fee or 0) + float(camp_fee or 0) + float(sports_fee or 0) + float(function_fee or 0) + float(transport_fee or 0) + float(lunch_fee or 0) + float(other_fee or 0)



        context = {

            'number': number,

            'date': date,

            'received_from': received_from,

            'gr_number': gr_number,

            'class': class_name,

            'cheque_number': cheque_number,

            'bank': bank,

            'admission_fee': admission_fee,

            'caution_fee': caution_fee,

            'stationary_fee': stationary_fee,

            'tution_fee': tution_fee,

            'camp_fee': camp_fee,

            'sports_fee': sports_fee,

            'function_fee': function_fee,

            'transport_fee': transport_fee,

            'lunch_fee': lunch_fee,

            'other_fee': other_fee,

            'total': total,

        }

        

        html = render_to_string('adminapp/reciept.html', context)

        print("second view...................")

        

        # Create a response object to send the PDF as a file

        response = HttpResponse(content_type='application/pdf')

        response['Content-Disposition'] = 'attachment; filename="receipt.pdf"'



        # Create PDF from HTML using xhtml2pdf

        pisa_status = pisa.CreatePDF(html, dest=response)

        if pisa_status.err:

            return HttpResponse('Error generating PDF', status=500)

        return response

    

class ReceiptView(TemplateView):

    template_name = "adminapp/reciept.html"


    def post(self,request):
        print("third view...................")
        student_registered = request.POST.get('student_registered')
        print(f' ==> [Line 5844]: \033[38;2;31;108;168m[student_registered]\033[0m({type(student_registered).__name__}) = \033[38;2;11;2;46m{student_registered}\033[0m')
        term = request.POST.get('term')
        print(f' ==> [Line 5845]: \033[38;2;227;95;220m[term]\033[0m({type(term).__name__}) = \033[38;2;183;62;1m{term}\033[0m')
        if student_registered:
            student_data = models.Student.objects.get(id=student_registered)
            first_name = student_data.first_name if student_data.first_name else ''
            last_name = student_data.last_name if student_data.last_name else ''
            received_from = first_name + ' ' + last_name
            parent_name = student_data.firstparent_name
            gr_number = student_data.gr_number
            class_name = student_data.standard.name
            cheque_number = request.POST.get('cheque_number')
            date = request.POST.get('date')
            number = request.POST.get('number','')
            bank = request.POST.get('bank')
            standard = student_data.standard
            try:
                basic_fee = models.BasicFee.objects.get(standard=standard,term=term,for_new_student=student_data.is_new_student)
                print(f' ==> [Line 11405]: \033[38;2;187;223;201m[basic_fee]\033[0m({type(basic_fee).__name__}) = \033[38;2;212;107;67m{basic_fee}\033[0m')
                print(f' ==> [Line 11405]: \033[38;2;136;207;206m[student_data.is_new_student]\033[0m({type(student_data.is_new_student).__name__}) = \033[38;2;22;246;165m{student_data.is_new_student}\033[0m')
            except Exception as e:
                print("Error", e)
                messages.error(request,f"Basic Fee Details is Not Found for this Student")
                return HttpResponse("Basic Fee Details not found for this student.", status=400)
                # return redirect("adminapp:generate_receipt")
            admission_fee = basic_fee.admission_fee if basic_fee.admission_fee else 0
            caution_fee = basic_fee.caution_fee if basic_fee.caution_fee else 0
            stationary_fee = basic_fee.stationary_fee if basic_fee.stationary_fee else 0
            tution_fee = basic_fee.tution_fee if basic_fee.tution_fee else 0
            camp_fee = basic_fee.camp_fee if basic_fee.camp_fee else 0 
            sports_fee = basic_fee.sports_fee if basic_fee.sports_fee else 0
            function_fee = basic_fee.function_fee if basic_fee.function_fee else 0
            transport_fee = basic_fee.transport_fee if basic_fee.transport_fee else 0
            lunch_fee = basic_fee.lunch_fee if basic_fee.lunch_fee else 0
            other_fee = basic_fee.other_fee if basic_fee.other_fee else 0
        else:
            student_id = request.POST.get('student_id')
            print(f' ==> [Line 5729]: \033[38;2;157;67;111m[student_id]\033[0m({type(student_id).__name__}) = \033[38;2;30;75;173m{student_id}\033[0m')
            student = request.POST.get('student')
            number = request.POST.get('number')
            date = request.POST.get('date')
            created_at = request.POST.get('created_at')
            if created_at:
                date = created_at
                
            try:
                if student_id:
                    student_data = models.Student.objects.get(id=student_id)
                else:
                    student_data = models.Student.objects.get(id=student)
            except:
                student_data = None
            if student_data:
                first_name = student_data.first_name if student_data.first_name else ''
                last_name = student_data.last_name if student_data.last_name else ''
                received_from = first_name + ' ' + last_name
                parent_name = student_data.firstparent_name
                gr_number = student_data.gr_number
                class_name = student_data.standard.name
            else:
                received_from = request.POST.get('full_name')
                parent_name = request.POST.get('parent_name')
                gr_number = request.POST.get('custom_gr_number')
                class_name = request.POST.get('class')
                
            cheque_number = request.POST.get('cheque_number')
            bank = request.POST.get('bank')
            admission_fee = request.POST.get('admission_fee')
            caution_fee = request.POST.get('caution_fee')
            stationary_fee = request.POST.get('stationary_fee')
            tution_fee = request.POST.get('tution_fee')
            camp_fee = request.POST.get('camp_fee') 
            sports_fee = request.POST.get('sports_fee') 
            function_fee = request.POST.get('function_fee')
            transport_fee = request.POST.get('transport_fee')
            lunch_fee = request.POST.get('lunch_fee')
            other_fee = request.POST.get('other_fee')
            
        total = float(admission_fee or 0) + float(caution_fee or 0) + float(stationary_fee or 0) + float(tution_fee or 0) + \
                float(camp_fee or 0) + float(sports_fee or 0) + float(function_fee or 0) + float(transport_fee or 0) + \
                float(lunch_fee or 0) + float(other_fee or 0)
        
        total_in_words_data = num2words(total)
        total_in_words = to_pascal_case(total_in_words_data)

        context = {
            'number': number,
            'date': date,
            'received_from': received_from,
            'parent_name': parent_name,
            'gr_number': gr_number,
            'class_name': class_name,
            'cheque_number': cheque_number if cheque_number else 'Cash',
            'bank': bank,
            'admission_fee': admission_fee,
            'caution_fee': caution_fee,
            'stationary_fee': stationary_fee,
            'tution_fee': tution_fee,
            'camp_fee': camp_fee,
            'sports_fee': sports_fee,
            'function_fee': function_fee,
            'transport_fee': transport_fee,
            'lunch_fee': lunch_fee,
            'other_fee': other_fee,
            'total': total,
            'total_in_words':total_in_words,
        }
        
        return render(request,'adminapp/reciept.html',context)


def to_pascal_case(word):

    word = word.lower().replace('-', ' ').replace(',', '')

    words = word.split()

    return ' '.join(word.capitalize() for word in words)  

class GenerateReceiptStudentView(TemplateView):
    template_name = "adminapp/generate_receipt_student.html"
    
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["students"] = models.Student.objects.filter(is_registered=True) 
        return context
    
 
# ----------------------------------------------- FRANCHISE_ENQUIRY CRUD ----------------------------------------------------------------------------------

class FranchiseEnquiryCreateView(SuperUserRequiredMixin,CreateView):
    model = usermodel.FranchiseEnquiry
    form_class = userforms.FranchiseEnquiryForm
    template_name = "adminapp/franchiseenquiry_add.html"
    success_url = reverse_lazy("adminapp:franchiseenquiry_list")
    
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["standard"] = models.Standard.objects.all() 
        return context

    def form_valid(self, form):
        obj = form.save()
        messages.success(self.request,"Franchise Enquiry Added Successfully")
        return super().form_valid(form)
    
    def form_invalid(self, form):
        response = super().form_invalid(form)
        print(form.errors)
        messages.error(self.request,"Error, Please try after sometime")
        return response
    
class FranchiseEnquiryListView(SuperUserRequiredMixin,ListView):
    model = usermodel.FranchiseEnquiry
    template_name = "adminapp/franchiseenquiry_list.html"
    context_object_name = "franchiseenquiry_data"
    
    def get_queryset(self):
        qs = super().get_queryset()
        qs = self.model.objects.order_by('-id')
        return qs 
    
class FranchiseEnquiryUpdateView(SuperUserRequiredMixin,UpdateView):
    model = usermodel.FranchiseEnquiry
    form_class = userforms.FranchiseEnquiryForm
    template_name = "adminapp/franchiseenquiry_update.html"
    success_url = reverse_lazy("adminapp:franchiseenquiry_list")
    
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["standard"] = models.Standard.objects.all() 
        return context
    
    def form_valid(self, form):
        obj = form.save() 
        messages.success(self.request,"Franchise Enquiry Updated Successfully")
        return super().form_valid(form)
    
    def form_invalid(self, form):
        response = super().form_invalid(form)
        messages.error(self.request,"Error, Please try after sometime")
        return response
    
class FranchiseEnquiryDeleteView(SuperUserRequiredMixin,DeleteView):
    model = usermodel.FranchiseEnquiry
    template_name = "adminapp/franchiseenquiry_list.html"
    success_url = reverse_lazy("adminapp:franchiseenquiry_list")
    
    def form_valid(self, form):
        messages.success(self.request,"Franchise Enquiry Deleted Successfully")
        return super().form_valid(form)

    def form_invalid(self, form):
        response = super().form_invalid(form)
        messages.error(self.request,"Error, Please try after sometime")
        return response

class FranchiseEnquiryDataTableAjaxView(SuperUserRequiredMixin,DataTableMixin,View):
    model = usermodel.FranchiseEnquiry
    queryset = usermodel.FranchiseEnquiry.objects.all().order_by('-id')
    
    def _get_actions(self, obj):
        """Get action buttons w/links."""
        return f'<a href="{obj.get_update_url()}" title="Edit" class="btn btn-primary btn-xs"><i class="fa fa-edit"></i></a> <a data-title="{obj}" title="Delete" onclick="showDeletemodal({obj.id})" data-bs-toggle="modal" class="btn btn-danger btn-xs btn-delete"><i class="fa fa-trash" style="color:white";></i></a>'
    def filter_queryset(self, qs):
        """Return the list of items for this view."""
        start_date = self.request.GET.get('start_date')
        end_date = self.request.GET.get('end_date')
        if self.search:
            return qs.filter(
                #  Q(state__icontains=self.search) |
                Q(name__icontains=self.search) |
                Q(location__icontains=self.search) |
                Q(address__icontains=self.search) |
                Q(phone__icontains=self.search) |
                Q(description__icontains=self.search) 
            )
        if start_date and end_date:
            start_date = parse_date(start_date)
            end_date = parse_date(end_date)
            qs = qs.filter(created_at__gte=start_date, created_at__lte=end_date)
            return qs
        return qs
    def prepare_results(self, qs,start_index):
        data = []
        for index,o in enumerate(qs):
            global_index = start_index + index + 1
            data.append({
                'id': global_index,
                'name': o.name,
                'location': o.location,
                'address': o.address,
                'description': o.description,
                'phone': o.phone,
                'image': o.image.url if o.image else '',
                'actions': self._get_actions(o)
            })
        return data
    def get(self, request, *args, **kwargs):
        start = int(request.GET.get('start', 0))  
        length = int(request.GET.get('length', 10))
        queryset = self.filter_queryset(self.queryset)
        paginator = Paginator(queryset, length)
        page_number = (start // length) + 1  
        paginated_queryset = paginator.get_page(page_number)
        data = self.prepare_results(paginated_queryset,start)
        response_data = {
            'draw': int(request.GET.get('draw', 0)),  
            'recordsTotal': queryset.count(),  
            'recordsFiltered': paginator.count,
            'data': data  
        }
        return JsonResponse(response_data)
