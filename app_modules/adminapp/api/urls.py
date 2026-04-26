from django.urls import path
from app_modules.adminapp.api import views
from rest_framework.routers import DefaultRouter
from app_modules.adminapp import models


router = DefaultRouter()
router.register(r'lunch',views.LunchViewSet,basename="lunch")
router.register(r'snacks',views.SnacksViewSet,basename="snacks")

router.register(r'breakfast',views.BreakFastViewSet,basename="breakfast")
router.register(r'holidays',views.HolidaysViewSet,basename="holidays")
router.register(r'events',views.EventsViewSet,basename="events")
router.register(r'course',views.CourseViewSet,basename="course")
router.register(r'stanrdard',views.StandardViewSet,basename="stanrdard")
router.register(r'nationality',views.NationalityViewSet,basename="nationality")
router.register(r'caste',views.CasteViewSet,basename="caste")
router.register(r'religion',views.ReligionViewSet,basename="religion")
router.register(r'studenthouse',views.StudentHouseViewSet,basename="studenthouse")
router.register(r'bloodgroupe',views.BloodGroupViewSet,basename="bloodgroupe")

router.register(r'designation',views.DesignationViewSet,basename="designation")
router.register(r'assignment',views.AssignmentViewSet,basename="assignment")
router.register(r'worksheet',views.WorksheetViewSet,basename="worksheet")
router.register(r'feedback',views.FeedbackViewSet,basename="feedback")
router.register(r'staff',views.StaffViewSet,basename="staff")
router.register(r'admissionenquery',views.AdmissionEnquiryViewSet,basename="admissionenquery")
router.register(r'admissionenqueryinline',views.AdmissionEnquiryInlineViewSet,basename="admissionenqueryinline")



urlpatterns = [
    path('index/', views.UserIndexViewSet.as_view(), name='admin-index'),
    path("login/", views.AdminLoginViewSet.as_view(), name="adminlogin"),
    path("logout/", views.AdminLogoutViewSet.as_view(), name="adminlogout"),
    path("register/", views.AdminRegisterViewSet.as_view(), name="adminregister"),
    path("forgotpassword/", views.AdminForgotPasswordViewSet.as_view(), name="adminforgotpassword"),
    path("reset-password/", views.AdminResetPasswordViewSet.as_view(), name="adminresetpassword"),
    
]

urlpatterns += router.urls