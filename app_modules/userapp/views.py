from django.shortcuts import render, redirect

from django.views.generic import TemplateView, UpdateView, DeleteView, DetailView, CreateView, ListView

from django.contrib.auth.views import LoginView, LogoutView

from django.urls import reverse_lazy

from django.contrib.auth import login, logout

from app_modules.adminapp.forms import CustomAuthenticationForm

from app_modules.adminapp import models

from app_modules.userapp import models as usermodels

from app_modules.userapp.models import ContactUs

from app_modules.userapp import forms

from django.contrib import messages

from django.views.decorators.cache import cache_page

from django.utils.decorators import method_decorator

from django.core.cache import cache

import hashlib

# Create your views here.

class UserExtraIndexView(TemplateView):

    template_name = "extratemp/index.html"

class UserIndexView(TemplateView):

    template_name = "userapp/index.html"



    def get_context_data(self, **kwargs):

        context = super().get_context_data(**kwargs)

        

        events = (models.Events.objects.all())

        blogs = (models.Blog.objects.all())

        staffs = (models.Staff.objects.filter(is_registered=True)[:4])

        testimonials = (models.Testimonial.objects.all())

                

        context["events"] = events

        context["blogs"] = blogs

        context["staffs"] = staffs

        context["testimonials"] = testimonials
        context["whatwedo"] = usermodels.UserWeDo.objects.all()
        context["programs"] = usermodels.Programs.objects.all()

        context["aboutus"] = usermodels.UserAbout.objects.last()

        return context





class UserAboutView(TemplateView):

    template_name = "userapp/about.html"



    def get_context_data(self, **kwargs):

        context = super().get_context_data(**kwargs)

        context["staffs"] = models.Staff.objects.filter(is_registered=True)[:4]

        context["aboutus"] = usermodels.UserAbout.objects.last()

        context["whychooseus"] = usermodels.WhyChooseUs.objects.all()

        context["foundational_skill"] = usermodels.FoundationalSkills.objects.all()

        context["founders"] = usermodels.Founders.objects.all()

        context["about_parameter"] = usermodels.AboutParameter.objects.all()

        return context



class UserServicesView(TemplateView):

    template_name = "userapp/services.html"



    def get_context_data(self, **kwargs):

        context = super().get_context_data(**kwargs)

        services = usermodels.Services.objects.all()

        context["services"] = services

        return context





class UserProgramsView(TemplateView):

    template_name = "userapp/programs.html"



    

class UserEventsView(TemplateView):

    template_name = "userapp/events.html"



    def get_context_data(self, **kwargs):

        context = super().get_context_data(**kwargs)

        context["events"] = models.Events.objects.all()

        return context





class UserAdmissionView(TemplateView):

    template_name = "userapp/admission.html"



    def get_context_data(self, **kwargs):

        context = super().get_context_data(**kwargs)

        context["standard"] = models.Standard.objects.all()

        return context



    def post(self, *args, **kwargs):

        form = forms.AdmissionForm(self.request.POST)

        if form.is_valid():

            obj = form.save()

            name = self.request.POST.get('name')

            gender = self.request.POST.get('gender')

            birthdate = self.request.POST.get('birthdate')

            standard = self.request.POST.get('standard')

            standard_data = models.Standard.objects.get(id=standard)

            inline = models.AdmissionEnquiryInline.objects.create(admission=obj,

                                                                  name=name,

                                                                  gender=gender,

                                                                  birthdate=birthdate,

                                                                  standard=standard_data

                                                                  )

            print(

                f' ==> [Line 52]: \033[38;2;53;195;110m[inline]\033[0m({type(inline).__name__}) = \033[38;2;230;231;238m{inline}\033[0m')

            messages.success(

                self.request, "Admission Form Submitted Successfully")

        else:

            messages.error(self.request, f'Error, {form.errors}')

            print(form.errors)

        return redirect("userapp:useradmission")





class UserCareerView(CreateView):

    model = models.Staff

    form_class = forms.StaffForm

    template_name = "userapp/career.html"

    success_url = reverse_lazy("userapp:usercareer")



    def get_context_data(self, **kwargs):

        context = super().get_context_data(**kwargs)

        context["positions"] = models.Position.objects.all()

        return context



    def form_valid(self, form):

        form

        messages.success(self.request, "Form Submitted Successfully")

        return super().form_valid(form)



    def form_invalid(self, form):

        response = super().form_invalid(form)

        print(form.errors)

        messages.error(self.request, "Error, Try After Sometime")

        return response





class UserContactView(CreateView):

    model = ContactUs

    form_class = forms.ContactUsForm

    template_name = "userapp/contact.html"

    success_url = reverse_lazy("userapp:usercontact")



    def form_valid(self, form):

        form

        messages.success(self.request, 'Form submitted Successfully')

        return super().form_valid(form)



    def form_invalid(self, form):

        response = super().form_invalid(form)

        messages.error(self.request, f'Error, {form.errors}')

        return response





class UserBlogView(TemplateView):

    template_name = "userapp/blog.html"



    def get_context_data(self, **kwargs):

        context = super().get_context_data(**kwargs)

        context["blogs"] = models.Blog.objects.all()

        return context





class UserBlogDetailView(DetailView):

    model = models.Blog

    template_name = "userapp/blog_detail.html"

    context_object_name = "blog_data"



    def get_context_data(self, **kwargs):

        context = super().get_context_data(**kwargs)

        context["blogs"] = models.Blog.objects.all()

        return context





class UserGalleryView(TemplateView):

    template_name = "userapp/gallery.html"



    def get_context_data(self, **kwargs):

        context = super().get_context_data(**kwargs)

        context["gallery"] = models.DailyPhotosDetails.objects.all().order_by(

            '-date')

        return context





class UserTeamView(TemplateView):

    template_name = "userapp/team.html"



    def get_context_data(self, **kwargs):

        context = super().get_context_data(**kwargs)

        context["staffs"] = models.Staff.objects.filter(is_registered=True)[:4]

        return context





class UserTestimonialView(TemplateView):

    template_name = "userapp/testimonial.html"



    def get_context_data(self, **kwargs):

        context = super().get_context_data(**kwargs)

        context["testimonials"] = models.Testimonial.objects.all()

        context["testimonial_video"] = models.TestimonialVideo.objects.all()

        return context





class UserLoginView(LoginView):

    template_name = "userapp/auth/login.html"

    authentication_form = CustomAuthenticationForm



    def form_valid(self, form):

        user = form.get_user()

        print(

            f' ==> [Line 54]: \033[38;2;179;144;247m[user]\033[0m({type(user).__name__}) = \033[38;2;126;224;150m{user}\033[0m')

        login(self.request, user)

        print(

            f' ==> [Line 53]: \033[38;2;158;151;16m[self.request.user]\033[0m({type(self.request.user).__name__}) = \033[38;2;154;218;180m{self.request.user}\033[0m')

        if user.is_superuser == True:

            return redirect("adminapp:adminindex")

        elif user.is_staff == True:

            return redirect("parentapp:parentindex")

        elif user.is_staff != True and user.is_superuser != True:

            return redirect("userapp:userindex")

        else:

            return redirect("parentapp:parentlogin")



    def form_invalid(self, form):

        response = super().form_invalid(form)

        print(form.errors)

        return response





class UserPrivacyPolicy(TemplateView):

    template_name = "userapp/privacypolicy.html"





class UserAccountDelete(TemplateView):

    template_name = "userapp/accountdelete.html"





class FoundersDetailView(DetailView):

    model = usermodels.Founders

    template_name = 'userapp/founders.html'

    context_object_name = "founder_data"



class FoundersListView(ListView):

    model = usermodels.Founders

    template_name = "userapp/founders_all.html"

    context_object_name = "founders"
    
class FranchiseEnquiryView(ListView):
    model = usermodels.FranchiseEnquiry
    template_name = "userapp/franchise_enquiry.html"
    context_object_name = "franchise"
    