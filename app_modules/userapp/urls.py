
from django.contrib import admin
from django.urls import path,include
from app_modules.userapp import views

app_name = "userapp"

urlpatterns = [
    
    path('',views.UserExtraIndexView.as_view(),name="userextraindex"),
    path('userindex/',views.UserIndexView.as_view(),name="userindex"),
    path('userabout/',views.UserAboutView.as_view(),name="userabout"),
    path('userservices/',views.UserServicesView.as_view(),name="userservices"),
    path('userprograms/',views.UserProgramsView.as_view(),name="userprograms"),
    path('userevents/',views.UserEventsView.as_view(),name="userevents"),
    path('useradmission/',views.UserAdmissionView.as_view(),name="useradmission"),
    path('usercareer/',views.UserCareerView.as_view(),name="usercareer"),
    path('usercontact/',views.UserContactView.as_view(),name="usercontact"),
    path('userblog/',views.UserBlogView.as_view(),name="userblog"),
    path('userblogdetail/<int:pk>/',views.UserBlogDetailView.as_view(),name="userblogdetail"),
    path('usergallery/',views.UserGalleryView.as_view(),name="usergallery"),
    path('userteam/',views.UserTeamView.as_view(),name="userteam"),
    path('usertestimonial/',views.UserTestimonialView.as_view(),name="usertestimonial"),
    path('userlogin/',views.UserLoginView.as_view(),name="userlogin"),
    path('userprivacypolicy/',views.UserPrivacyPolicy.as_view(),name="userprivacypolicy"),
    path('useraccountdelete/',views.UserAccountDelete.as_view(),name="useraccountdelete"),
    path('userfounders/<int:pk>/',views.FoundersDetailView.as_view(),name="userfounders"),
    path('userfoundersall/',views.FoundersListView.as_view(),name="userfoundersall"),
    path('franchise_enquiry/',views.FranchiseEnquiryView.as_view(),name="franchise_enquiry"),
    
] 
