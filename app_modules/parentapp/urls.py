from django.contrib import admin
from django.urls import path,include
from app_modules.parentapp import views

app_name = "parentapp"

urlpatterns = [
    path('parentlogin/',views.ParentLoginView.as_view(),name='parentlogin'),
    path('parentforgotpassword/',views.ForgotPassowrdView.as_view(),name='parentforgotpassword'),
    path('parentindex/',views.ParentIndexView.as_view(),name='parentindex'),
    
    path('parent_messages/',views.ParentMessageListView.as_view(),name='parent_messages'),
    path('parent_leaverequest/',views.StudentLeaveRequestView.as_view(),name='parent_leaverequest'),
    path('parent_holiday/',views.StudentHolidayView.as_view(),name='parent_holiday'),
    path('parent_event/',views.StudentEventView.as_view(),name='parent_event'),
    
    path('parent_assignment/',views.StudentAssignmentView.as_view(),name='parent_assignment'),
    path('parent_worksheet/',views.StudentWorksheetView.as_view(),name='parent_worksheet'),
    path('parent_gallery/',views.StudentGalleryView.as_view(),name='parent_gallery'),
    path('parent_meal/',views.StudentMealView.as_view(),name='parent_meal'),
    
    path('parent_leavelist/',views.StudentLeaveList.as_view(),name='parent_leavelist'),
    path('parent_syllabus/',views.StudentSyllabusView.as_view(),name='parent_syllabus'),
    
    path('newletteradd/',views.newletteradd,name='newletteradd'),
    
    path('parent_studentfee/',views.StudentFeeDetailView.as_view(),name='parent_studentfee'),
    path('parent_studentfeedback/',views.StudentFeedbackListView.as_view(),name='parent_studentfeedback'),
    path('parent_studentfeedbackadd/',views.StudentFeedbackCreateView.as_view(),name='parent_studentfeedbackadd'),
    path('parent_timetable/',views.StudentTimeTableView.as_view(),name='parent_timetable'),
    path('parent_profile/',views.StudentProfileView.as_view(),name='parent_profile'),
    path('parent_attendance/',views.StudentAttendanceView.as_view(),name='parent_attendance'),
    path('parent_attendance/ajax/',views.StudentAttendanceView.as_view(),name='parent_attendanceajax'),
    
    
    
] 