from django.urls import path

from app_modules.parentapp.api import views

from rest_framework.routers import DefaultRouter



router = DefaultRouter()



router.register(r'studentleave',views.StudentLeaveRequestView,basename="studentleave")

router.register(r'parent_feedback',views.ParentFeedbackView,basename="parent_feedback")

router.register(r'parent_message',views.ParentMessageView,basename="parent_message")





urlpatterns = [

    

    path('parentlogin/',views.ParentLoginViewSet.as_view(),name='parentlogin'),

    path('parentlogout/',views.ParentLogoutViewSet.as_view(),name='parentlogout'),   # Not-Working

    path('parentforgotpassword/',views.ParentForgotPasswordView.as_view(),name='parentforgotpassword'),

    path('parentchangepassword/<int:user>/',views.ParentChangePasswordView.as_view(),name='parentchangepassword'),

    

    path('parentindex/',views.ParentIndexView.as_view(),name='parentindex'),

    path('parentdailyphoto/',views.ParentDailyPhotosView.as_view(),name='parentdailyphoto'),

    

    

    path('timetableview/',views.TimeTableDetailView.as_view(),name='timetableview'),

    path('attendanceview/',views.AttendanceDetailView.as_view(),name='attendanceview'),

    path('mealview/',views.MealDetailView.as_view(),name='mealview'),

    

    path('holidayview/',views.HolidayDetailView.as_view(),name='holidayview'),

    path('eventview/',views.EventDetailView.as_view(),name='eventview'),

    

    path('assignmentview/',views.AssignmentDetailView.as_view(),name='assignmentview'),

    path('worksheetview/',views.WorksheetDetailView.as_view(),name='worksheetview'),

    path('syllabusview/',views.SyllabusDetailView.as_view(),name='syllabusview'),

    

    path('parentprofile/',views.ParentProfileView.as_view(),name="parentprofile"),

    

    path('parentfeedetail/',views.ParentFeeDetail.as_view(),name="parentfeedetail"),

    path('receiptpdfapi/',views.GeneratePDFReceiptView.as_view(),name="receiptpdfapi"),

]



urlpatterns += router.urls

