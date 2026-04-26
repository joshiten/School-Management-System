from django.contrib import admin

from django.urls import path,include

from app_modules.adminapp import views



app_name = "adminapp"



urlpatterns = [

    path('adminindex/',views.UserIndexView.as_view(),name="adminindex"),

    

    # ------------------------------------------- AUTHENTICATION URLs --------------------------------------------------------------

    

    path('adminlogin/',views.AdminLoginView.as_view(),name="adminlogin"),

    path('adminlogout/',views.AdminLogoutView.as_view(),name="adminlogout"),

    path('adminregister/',views.AdminRegisterView.as_view(),name="adminregister"),

    path('adminforgot/',views.AdminForgotPassword.as_view(),name="adminforgot"),

    path('adminreset/',views.AdminResetPassword.as_view(),name="adminreset"),


    # ------------------------------------ MEAL URLs --------------------------------------------------------------

    

    path('meal_add/',views.MealCreateView.as_view(),name="meal_add"),

    path('meal_list/',views.MealListView.as_view(),name="meal_list"),

    path('meal_update/<int:pk>/',views.MealUpdateView.as_view(),name="meal_update"),

    path('meal_delete/<int:pk>/',views.MealDeleteView.as_view(),name="meal_delete"),

    # path('mealajax/',views.MealDataTableAjaxView.as_view(),name="mealajax"),



    # ------------------------------------ BREAKFAST URLs --------------------------------------------------------------

    

    path('breakfast_add/',views.BreakFastCreateView.as_view(),name="breakfast_add"),

    path('breakfast_list/',views.BreakFastListView.as_view(),name="breakfast_list"),

    path('breakfast_update/<int:pk>/',views.BreakFastUpdateView.as_view(),name="breakfast_update"),

    path('breakfast_delete/<int:pk>/',views.BreakFastDeleteView.as_view(),name="breakfast_delete"),

    path('breakfastajax/',views.BreakFastDataTableAjaxView.as_view(),name="breakfastajax"),

    

    # ----------------------------- SNACKS URLs --------------------------------------------------------------

    

    path('snacks_add/',views.SnackCreateView.as_view(),name="snacks_add"),

    path('snacks_list/',views.SnackListView.as_view(),name="snacks_list"),

    path('snacks_update/<int:pk>/',views.SnackUpdateView.as_view(),name="snacks_update"),

    path('snacks_delete/<int:pk>/',views.SnackDeleteView.as_view(),name="snacks_delete"),

    path('snacksajax/',views.SnacksDataTableAjaxView.as_view(),name="snacksajax"),

    

    # ------------------------------- LUNCH URLs --------------------------------------------------------------

    

    path('lunch_add/',views.LunchCreateView.as_view(),name="lunch_add"),

    path('lunch_list/',views.LunchListView.as_view(),name="lunch_list"),

    path('lunch_update/<int:pk>/',views.LunchUpdateView.as_view(),name="lunch_update"),

    path('lunch_delete/<int:pk>/',views.LunchDeleteView.as_view(),name="lunch_delete"),

    path('lunchajax/',views.LunchDataTableAjaxView.as_view(),name="lunchajax"),

    

    # -------------------------------- COURSE URLs --------------------------------------------------------------

    

    path('course_add/',views.CourseCreateView.as_view(),name="course_add"),

    path('course_list/',views.CourseListView.as_view(),name="course_list"),

    path('course_update/<int:pk>/',views.CourseUpdateView.as_view(),name="course_update"),

    path('course_delete/<int:pk>/',views.CourseDeleteView.as_view(),name="course_delete"),

    path('courseajax/',views.CourseDataTableAjaxView.as_view(),name="courseajax"),

    

    # ------------------------------ STANDARD URLs --------------------------------------------------------------

    

    path('standard_add/',views.StandardCreateView.as_view(),name="standard_add"),

    path('standard_list/',views.StandardListView.as_view(),name="standard_list"),

    path('standard_update/<int:pk>/',views.StandardUpdateView.as_view(),name="standard_update"),

    path('standard_delete/<int:pk>/',views.StandardDeleteView.as_view(),name="standard_delete"),

    path('standardajax/',views.StandardDataTableAjaxView.as_view(),name="standardajax"),

    

    # ------------------------------ NATIONALITY URLs --------------------------------------------------------------

    

    path('nationality_add/',views.NationalityCreateView.as_view(),name="nationality_add"),

    path('nationality_list/',views.NationalityListView.as_view(),name="nationality_list"),

    path('nationality_update/<int:pk>/',views.NationalityUpdateView.as_view(),name="nationality_update"),

    path('nationality_delete/<int:pk>/',views.NationalityDeleteView.as_view(),name="nationality_delete"),

    path('nationalityajax/',views.NationalityDataTableAjaxView.as_view(),name="nationalityajax"),

    

    # ------------------------------ CASTE URLs --------------------------------------------------------------

    

    path('caste_add/',views.CasteCreateView.as_view(),name="caste_add"),

    path('caste_list/',views.CasteListView.as_view(),name="caste_list"),

    path('caste_update/<int:pk>/',views.CasteUpdateView.as_view(),name="caste_update"),

    path('caste_delete/<int:pk>/',views.CasteDeleteView.as_view(),name="caste_delete"),

    path('casteajax/',views.CasteDataTableAjaxView.as_view(),name="casteajax"),

    

    # ------------------------------ RELIGION URLs --------------------------------------------------------------

    

    path('religion_add/',views.ReligionCreateView.as_view(),name="religion_add"),

    path('religion_list/',views.ReligionListView.as_view(),name="religion_list"),

    path('religion_update/<int:pk>/',views.ReligionUpdateView.as_view(),name="religion_update"),

    path('religion_delete/<int:pk>/',views.ReligionDeleteView.as_view(),name="religion_delete"),

    path('religionajax/',views.ReligionDataTableAjaxView.as_view(),name="religionajax"),

    

    # ------------------------------ STUDENT_HOUSE URLs --------------------------------------------------------------

    

    path('studenthouse_add/',views.StudentHouseCreateView.as_view(),name="studenthouse_add"),

    path('studenthouse_list/',views.StudentHouseListView.as_view(),name="studenthouse_list"),

    path('studenthouse_update/<int:pk>/',views.StudentHouseUpdateView.as_view(),name="studenthouse_update"),

    path('studenthouse_delete/<int:pk>/',views.StudentHouseDeleteView.as_view(),name="studenthouse_delete"),

    path('studenthouseajax/',views.StudentHouseDataTableAjaxView.as_view(),name="studenthouseajax"),

    

    # ------------------------------ BLOOD_GROUP URLs --------------------------------------------------------------

    

    path('bloodgroup_add/',views.BloodGroupCreateView.as_view(),name="bloodgroup_add"),

    path('bloodgroup_list/',views.BloodGroupListView.as_view(),name="bloodgroup_list"),

    path('bloodgroup_update/<int:pk>/',views.BloodGroupUpdateView.as_view(),name="bloodgroup_update"),

    path('bloodgroup_delete/<int:pk>/',views.BloodGroupDeleteView.as_view(),name="bloodgroup_delete"),

    path('bloodgroupajax/',views.BloodGroupDataTableAjaxView.as_view(),name="bloodgroupajax"),

    

    # ------------------------------ DESIGNATION URLs --------------------------------------------------------------

    

    path('designation_add/',views.DesignationCreateView.as_view(),name="designation_add"),

    path('designation_list/',views.DesignationListView.as_view(),name="designation_list"),

    path('designation_update/<int:pk>/',views.DesignationUpdateView.as_view(),name="designation_update"),

    path('designation_delete/<int:pk>/',views.DesignationDeleteView.as_view(),name="designation_delete"),

    path('designationajax/',views.DesignationDataTableAjaxView.as_view(),name="designationajax"),

    

    # ------------------------------ POSITION URLs --------------------------------------------------------------

    

    path('position_add/',views.PositionCreateView.as_view(),name="position_add"),

    path('position_list/',views.PositionListView.as_view(),name="position_list"),

    path('position_update/<int:pk>/',views.PositionUpdateView.as_view(),name="position_update"),

    path('position_delete/<int:pk>/',views.PositionDeleteView.as_view(),name="position_delete"),

    path('positionajax/',views.PositionDataTableAjaxView.as_view(),name="positionajax"),

    

    # ---------------------------- HOLIDAYS URLs --------------------------------------------------------------

    

    path('holiday_add/',views.HolidayCreateView.as_view(),name="holiday_add"),

    path('holiday_list/',views.HolidayListView.as_view(),name="holiday_list"),

    path('holiday_update/<int:pk>/',views.HolidayUpdateView.as_view(),name="holiday_update"),

    path('holiday_delete/<int:pk>/',views.HolidayDeleteView.as_view(),name="holiday_delete"),

    path('holidayajax/',views.HolidaysDataTableAjaxView.as_view(),name="holidayajax"),

    

    # ------------------------------ EVENTS URLs --------------------------------------------------------------

    

    path('event_add/',views.EventCreateView.as_view(),name="event_add"),

    path('event_list/',views.EventListView.as_view(),name="event_list"),

    path('event_update/<int:pk>/',views.EventUpdateView.as_view(),name="event_update"),

    path('event_delete/<int:pk>/',views.EventDeleteView.as_view(),name="event_delete"),

    path('eventajax/',views.EventsDataTableAjaxView.as_view(),name="eventajax"),

 

    # ---------------------------------- ASSIGNMENT URLs --------------------------------------------------------------

    

    path('assignment_add/',views.AssignmentCreateView.as_view(),name="assignment_add"),

    path('assignment_list/',views.AssignmentListView.as_view(),name="assignment_list"),

    path('assignment_update/<int:pk>/',views.AssignmentUpdateView.as_view(),name="assignment_update"),

    path('assignment_delete/<int:pk>/',views.AssignmentDeleteView.as_view(),name="assignment_delete"),

    path('assignmentajax/',views.AssignmentDataTableAjaxView.as_view(),name="assignmentajax"),

    

    # ---------------------------------- WORKSHEET URLs --------------------------------------------------------------

    

    path('worksheet_add/',views.WorksheetCreateView.as_view(),name="worksheet_add"),

    path('worksheet_list/',views.WorksheetListView.as_view(),name="worksheet_list"),

    path('worksheet_update/<int:pk>/',views.WorksheetUpdateView.as_view(),name="worksheet_update"),

    path('worksheet_delete/<int:pk>/',views.WorksheetDeleteView.as_view(),name="worksheet_delete"),

    path('worksheetajax/',views.WorksheetDataTableAjaxView.as_view(),name="worksheetajax"),

       

    # --------------------------------- FEEDBACK URLs --------------------------------------------------------------

    

    path('feedback_add/',views.FeedbackCreateView.as_view(),name="feedback_add"),

    path('feedback_list/',views.FeedbackListView.as_view(),name="feedback_list"),

    path('feedback_delete/<int:pk>/',views.FeedbackDeleteView.as_view(),name="feedback_delete"),

    path('feedbackajax/',views.FeedbackDataTableAjaxView.as_view(),name="feedbackajax"),

    

    # ------------------------------------ STAFF URLs --------------------------------------------------------------

    

    path('staff_add/',views.StaffCreateView.as_view(),name="staff_add"),

    path('staff_list/',views.StaffListView.as_view(),name="staff_list"),

    path('staffcareer_list/',views.StaffCareerListView.as_view(),name="staffcareer_list"),

    path('staff_update/<int:pk>/',views.StaffUpdateView.as_view(),name="staff_update"),

    path('staff_delete/<int:pk>/',views.StaffDeleteView.as_view(),name="staff_delete"),

    path('staffajax/',views.StaffDataTableAjaxView.as_view(),name="staffajax"),

    path('staffcareerajax/',views.StaffCareerDataTableAjaxView.as_view(),name="staffcareerajax"),

      

    # ------------------------------------ ADMISSION_ENQUIRY URLs --------------------------------------------------------------

    

    path('admissionenquiry_add/',views.AdmissionEnquiryCreateView.as_view(),name="admissionenquiry_add"),

    path('admissionenquiry_list/',views.AdmissionEnquiryListView.as_view(),name="admissionenquiry_list"),

    path('admissionenquiryajax/',views.AdmissionEnquiryDataTableMixin.as_view(),name="admissionenquiryajax"),

    path('admissionenquiry_update/<int:pk>/',views.AdmissionEnquiryUpdateView.as_view(),name="admissionenquiry_update"),

    path('admissionenquiry_delete/<int:pk>/',views.AdmissionEnquiryDeleteView.as_view(),name="admissionenquiry_delete"),

    path('admissionenquiry_detail/<int:pk>/',views.AdmissionEnquiryDetailView.as_view(),name="admissionenquiry_detail"),

    path('followup_delete/<int:pk>/',views.FollowDetailsDeleteView.as_view(),name="followup_delete"),

    

    # ------------------------------------ DAILY_PHOTOS URLs --------------------------------------------------------------

    

    path('dailyphotos_add/',views.DailyPhotosDetailsCreateView.as_view(),name="dailyphotos_add"),

    path('dailyphotos_list/',views.DailyPhotosDetailsListView.as_view(),name="dailyphotos_list"),

    path('dailyphotos_update/<int:pk>/',views.DailyPhotosDetailsUpdateView.as_view(),name="dailyphotos_update"),

    path('dailyphotos_delete/<int:pk>/',views.DailyPhotosDetailsDeleteView.as_view(),name="dailyphotos_delete"),

    path('dailyphotosajax/',views.DailyPhotosDetailsDataTableAjaxView.as_view(),name="dailyphotosajax"),

    

    # ------------------------------------ TIMETABLE URLs --------------------------------------------------------------

    

    path('timetable_add/',views.TimeTableCreateView.as_view(),name="timetable_add"),

    path('timetable_list/',views.TimeTableListView.as_view(),name="timetable_list"),

    path('timetable_update/<int:pk>/',views.TimeTableUpdateView.as_view(),name="timetable_update"),

    path('timetable_delete/<int:pk>/',views.TimeTableDeleteView.as_view(),name="timetable_delete"),

    path('timetableajax/',views.TimeTableDataTableAjaxView.as_view(),name="timetableajax"),

    

    # ------------------------------------ STUDENT URLs --------------------------------------------------------------

    

    path('student_add/',views.StudentCreateView.as_view(),name="student_add"),

    path('student_list/',views.StudentListView.as_view(),name="student_list"),

    path('studentregistered_list/',views.StudentRegisteredListView.as_view(),name="studentregistered_list"),

    path('student_update/<int:pk>/',views.StudentUpdateView.as_view(),name="student_update"),

    path('student_delete/<int:pk>/',views.StudentDeleteView.as_view(),name="student_delete"),

    path('studentajax/',views.StudentDataTableAjaxView.as_view(),name="studentajax"),

    path('student_detail_download/<int:pk>/',views.StudentDetailDownload.as_view(),name="student_detail_download"),
       

    # ------------------------------------ MESSAGES URLs --------------------------------------------------------------

    

    path('messages_add/',views.MessagesCreateView.as_view(),name="messages_add"),

    path('messages_list/',views.MessagesListView.as_view(),name="messages_list"),

    path('mark_seen/<int:pk>/',views.mark_seen,name="mark_seen"),

    

    path('messages_update/<int:pk>/',views.MessagesUpdateView.as_view(),name="messages_update"),

    path('messages_delete/<int:pk>/',views.MessagesDeleteView.as_view(),name="messages_delete"),

    path('messages_detail/<int:pk>/',views.MessagesDetailView.as_view(),name="messages_detail"),

    

    # ------------------------------------ STUDENT_LEAVE_REQUEST URLs --------------------------------------------------------------

    

    path('studentleaverequest_add/',views.StudentLeaveRequestCreateView.as_view(),name="studentleaverequest_add"),

    path('studentleaverequest_list/',views.StudentLeaveRequestListView.as_view(),name="studentleaverequest_list"),

    path('studentleaverequest_update/<int:pk>/',views.StudentLeaveRequestUpdateView.as_view(),name="studentleaverequest_update"),

    path('studentleaverequest_delete/<int:pk>/',views.StudentLeaveRequestDeleteView.as_view(),name="studentleaverequest_delete"),      

    path('studentleaverequest_detail/<int:pk>/',views.StudentLeaveRequestDetailView.as_view(),name="studentleaverequest_detail"),      

    path('studentleaverequestajax/',views.StudentLeaveRequestDataTableAjaxView.as_view(),name="studentleaverequestajax"),



    # ------------------------------------ SYLLABUS URLs --------------------------------------------------------------

    

    path('syllabus_add/',views.SyllabusCreateView.as_view(),name="syllabus_add"),

    path('syllabus_list/',views.SyllabusListView.as_view(),name="syllabus_list"),

    path('syllabus_update/<int:pk>/',views.SyllabusUpdateView.as_view(),name="syllabus_update"),

    path('syllabus_delete/<int:pk>/',views.SyllabusDeleteView.as_view(),name="syllabus_delete"),

    path('syllabus_detail/<int:pk>/',views.SyllabusDetailView.as_view(),name="syllabus_detail"),

    path('syllabusajax/',views.SyllabusDataTableAjaxView.as_view(),name="syllabusajax"),

    

    # ------------------------------------ BASIC_FEE URLs --------------------------------------------------------------

    

    path('basicfee_add/',views.BasicFeeCreateView.as_view(),name="basicfee_add"),

    path('basicfee_list/',views.BasicFeeListView.as_view(),name="basicfee_list"),

    path('basicfee_update/<int:pk>/',views.BasicFeeUpdateView.as_view(),name="basicfee_update"),

    path('basicfee_delete/<int:pk>/',views.BasicFeeDeleteView.as_view(),name="basicfee_delete"),

    path('basicfeeajax/',views.BasicFeeDataTableAjaxView.as_view(),name="basicfeeajax"),

    

    # ------------------------------------ STUDENT_FEE_DETAIL URLs --------------------------------------------------------------

    

    path('studentfeedetail_add/',views.StudentFeeDetailCreateView.as_view(),name="studentfeedetail_add"),

    path('studentfeedetail_list/',views.StudentFeeDetailListView.as_view(),name="studentfeedetail_list"),

    path('studentfeedetail_update/<int:pk>/',views.StudentFeeDetailUpdateView.as_view(),name="studentfeedetail_update"),

    path('studentfeedetail_delete/<int:pk>/',views.StudentFeeDetailDeleteView.as_view(),name="studentfeedetail_delete"),

    path('studentfeedetail_detail/<int:pk>/',views.StudentFeeDetailView.as_view(),name="studentfeedetail_detail"),

    path('studentfeedetailajax/',views.StudentFeeDetailDataTableAjaxView.as_view(),name="studentfeedetailajax"),

    

    # ------------------------------------ IDCARD_TEMPLATE URLs --------------------------------------------------------------

    

    path('idcardtemplate_add/',views.IDCardTemplateCreateView.as_view(),name="idcardtemplate_add"),

    path('idcardtemplate_list/',views.IDCardTemplateListView.as_view(),name="idcardtemplate_list"),

    path('idcardtemplate_update/<int:pk>/',views.IDCardTemplateUpdateView.as_view(),name="idcardtemplate_update"),

    path('idcardtemplate_delete/<int:pk>/',views.IDCardTemplateDeleteView.as_view(),name="idcardtemplate_delete"),

    

    path('idcard_generation/',views.IDCardGenerationView.as_view(),name="idcard_generation"),

    path('get_students_by_standard/<int:id>/',views.get_students_by_standard,name="get_students_by_standard"),

    path('icard/<int:pk>/',views.ICardView.as_view(),name="icard"),

    path('idcard/',views.IDCardView.as_view(),name="idcard"),

    path('download_student_pdf/<int:id>/',views.download_student_pdf,name="download_student_pdf"),

    

    # ------------------------------------ STUDENT_ATTENDANCE URLs --------------------------------------------------------------

    

    path('studentmark_attendance/',views.StudentMarkAttendance.as_view(),name="studentmark_attendance"),

    path('studentlist_attendance/',views.StudentListAttendance.as_view(),name="studentlist_attendance"),

    

    # ------------------------------------ STUDENT_PARENT_LOGIN URLs --------------------------------------------------------------

    

    path('studentparent_login/',views.StudentParentLogin.as_view(),name="studentparent_login"),

    path('parentlogin_delete/<int:pk>/',views.StudentParentLoginDelete,name="parentlogin_delete"),

    

    # ------------------------------------ BLOGs URLs --------------------------------------------------------------

    

    path('blog_add/',views.BlogCreateView.as_view(),name="blog_add"),

    path('blog_list/',views.BlogListView.as_view(),name="blog_list"),

    path('blog_update/<int:pk>/',views.BlogUpdateView.as_view(),name="blog_update"),

    path('blog_delete/<int:pk>/',views.BlogDeleteView.as_view(),name="blog_delete"),

    path('blogajax/',views.BlogDataTableAjaxView.as_view(),name="blogajax"),

    

    # ------------------------------------ TESTIMONIAL URLs --------------------------------------------------------------

    

    path('testimonial_add/',views.TestimonialCreateView.as_view(),name="testimonial_add"),

    path('testimonial_list/',views.TestimonialListView.as_view(),name="testimonial_list"),

    path('testimonial_update/<int:pk>/',views.TestimonialUpdateView.as_view(),name="testimonial_update"),

    path('testimonial_delete/<int:pk>/',views.TestimonialDeleteView.as_view(),name="testimonial_delete"),

    path('testimonialajax/',views.TestimonialDataTableAjaxView.as_view(),name="testimonialajax"),

    

    # ------------------------------------ TESTIMONIAL_VIDEO URLs --------------------------------------------------------------

    

    path('testimonialvideo_add/',views.TestimonialVideoCreateView.as_view(),name="testimonialvideo_add"),

    path('testimonialvideo_list/',views.TestimonialVideoListView.as_view(),name="testimonialvideo_list"),

    path('testimonialvideo_update/<int:pk>/',views.TestimonialVideoUpdateView.as_view(),name="testimonialvideo_update"),

    path('testimonialvideo_delete/<int:pk>/',views.TestimonialVideoDeleteView.as_view(),name="testimonialvideo_delete"),

    path('testimonialvideoajax/',views.TestimonialVideoDataTableAjaxView.as_view(),name="testimonialvideoajax"),

    

    # ------------------------------------ BASIC_DETAILS URLs --------------------------------------------------------------

    

    path('basicdetails_add/',views.BasicDetailsCreateView.as_view(),name="basicdetails_add"),

    path('basicdetails_list/',views.BasicDetailsListView.as_view(),name="basicdetails_list"),

    path('basicdetails_update/<int:pk>/',views.BasicDetailsUpdateView.as_view(),name="basicdetails_update"),

    path('basicdetails_delete/<int:pk>/',views.BasicDetailsDeleteView.as_view(),name="basicdetails_delete"),

    

    # ------------------------------------ BASIC_IMAGES URLs --------------------------------------------------------------

    

    path('basicimages_add/',views.BasicImagesCreateView.as_view(),name="basicimages_add"),

    path('basicimages_list/',views.BasicImagesListView.as_view(),name="basicimages_list"),

    path('basicimages_update/<int:pk>/',views.BasicImagesUpdateView.as_view(),name="basicimages_update"),

    path('basicimages_delete/<int:pk>/',views.BasicImagesDeleteView.as_view(),name="basicimages_delete"),

    

    # ------------------------------------ USER_ABOUT URLs --------------------------------------------------------------

    

    path('userabout_add/',views.UserAboutCreateView.as_view(),name="userabout_add"),

    path('userabout_list/',views.UserAboutListView.as_view(),name="userabout_list"),

    path('userabout_update/<int:pk>/',views.UserAboutUpdateView.as_view(),name="userabout_update"),

    path('userabout_delete/<int:pk>/',views.UserAboutDeleteView.as_view(),name="userabout_delete"),

    

    # ------------------------------------ ABOUT_PARAMETER URLs --------------------------------------------------------------

    

    path('aboutparameter_add/',views.AboutParameterCreateView.as_view(),name="aboutparameter_add"),

    path('aboutparameter_list/',views.AboutParameterListView.as_view(),name="aboutparameter_list"),

    path('aboutparameter_update/<int:pk>/',views.AboutParameterUpdateView.as_view(),name="aboutparameter_update"),

    path('aboutparameter_delete/<int:pk>/',views.AboutParameterDeleteView.as_view(),name="aboutparameter_delete"),

    path('aboutparameterajax/',views.AboutParameterDataTableAjaxView.as_view(),name="aboutparameterajax"),

    

    # ------------------------------------ USER_WE_DO URLs --------------------------------------------------------------

    

    path('userwedo_add/',views.UserWeDoCreateView.as_view(),name="userwedo_add"),

    path('userwedo_list/',views.UserWeDoListView.as_view(),name="userwedo_list"),

    path('userwedo_update/<int:pk>/',views.UserWeDoUpdateView.as_view(),name="userwedo_update"),

    path('userwedo_delete/<int:pk>/',views.UserWeDoDeleteView.as_view(),name="userwedo_delete"),

    path('userwedoajax/',views.UserWeDoDataTableAjaxView.as_view(),name="userwedoajax"),

    

    # ------------------------------------ WHY_CHOOSE_US URLs --------------------------------------------------------------

    

    path('whychooseus_add/',views.WhyChooseUsCreateView.as_view(),name="whychooseus_add"),

    path('whychooseus_list/',views.WhyChooseUsListView.as_view(),name="whychooseus_list"),

    path('whychooseus_update/<int:pk>/',views.WhyChooseUsUpdateView.as_view(),name="whychooseus_update"),

    path('whychooseus_delete/<int:pk>/',views.WhyChooseUsDeleteView.as_view(),name="whychooseus_delete"),

    path('whychooseusajax/',views.WhyChooseUsDataTableAjaxView.as_view(),name="whychooseusajax"),

    

    # ------------------------------------ FOUNDATIONAL_SKILLS URLs --------------------------------------------------------------

    

    path('foundationalskills_add/',views.FoundationalSkillsCreateView.as_view(),name="foundationalskills_add"),

    path('foundationalskills_list/',views.FoundationalSkillsListView.as_view(),name="foundationalskills_list"),

    path('foundationalskills_update/<int:pk>/',views.FoundationalSkillsUpdateView.as_view(),name="foundationalskills_update"),

    path('foundationalskills_delete/<int:pk>/',views.FoundationalSkillsDeleteView.as_view(),name="foundationalskills_delete"),

    path('foundationalskillsajax/',views.FoundationalSkillsDataTableAjaxView.as_view(),name="foundationalskillsajax"),

    

    # ------------------------------------ CLASS_TIMING URLs --------------------------------------------------------------

    

    path('classtiming_add/',views.ClassTimingCreateView.as_view(),name="classtiming_add"),

    path('classtiming_list/',views.ClassTimingListView.as_view(),name="classtiming_list"),

    path('classtiming_update/<int:pk>/',views.ClassTimingUpdateView.as_view(),name="classtiming_update"),

    path('classtiming_delete/<int:pk>/',views.ClassTimingDeleteView.as_view(),name="classtiming_delete"),

    path('classtimingajax/',views.ClassTimingDataTableAjaxView.as_view(),name="classtimingajax"),

    

    # ------------------------------------ SERVICES URLs --------------------------------------------------------------

    

    path('services_add/',views.ServicesCreateView.as_view(),name="services_add"),

    path('services_list/',views.ServicesListView.as_view(),name="services_list"),

    path('services_update/<int:pk>/',views.ServicesUpdateView.as_view(),name="services_update"),

    path('services_delete/<int:pk>/',views.ServicesDeleteView.as_view(),name="services_delete"),

    path('servicesajax/',views.ServicesDataTableAjaxView.as_view(),name="servicesajax"),

    

    # ------------------------------------ FOUNDERS URLs --------------------------------------------------------------

    

    path('founders_add/',views.FoundersCreateView.as_view(),name="founders_add"),

    path('founders_list/',views.FoundersListView.as_view(),name="founders_list"),

    path('founders_update/<int:pk>/',views.FoundersUpdateView.as_view(),name="founders_update"),

    path('founders_delete/<int:pk>/',views.FoundersDeleteView.as_view(),name="founders_delete"),

    path('foundersajax/',views.FoundersDataTableAjaxView.as_view(),name="foundersajax"),

    # ------------------------------------ PROGRAMS URLs --------------------------------------------------------------
    
    path('programs_add/',views.ProgramsCreateView.as_view(),name="programs_add"),
    path('programs_list/',views.ProgramsListView.as_view(),name="programs_list"),
    path('programs_update/<int:pk>/',views.ProgramsUpdateView.as_view(),name="programs_update"),
    path('programs_delete/<int:pk>/',views.ProgramsDeleteView.as_view(),name="programs_delete"),
    path('programsajax/',views.ProgramsDataTableAjaxView.as_view(),name="programsajax"),
    

    path('generate_receipt/',views.GenerateReceiptView.as_view(),name="generate_receipt"),

    path('receiptview/',views.ReceiptView.as_view(),name="receiptview"),

    path('generate_receipt_student/',views.GenerateReceiptStudentView.as_view(),name="generate_receipt_student"),
    
    # ------------------------------------ FRANCHISE_ENQUIRY URLs --------------------------------------------------------------
    
    path('franchiseenquiry_add/',views.FranchiseEnquiryCreateView.as_view(),name="franchiseenquiry_add"),
    path('franchiseenquiry_list/',views.FranchiseEnquiryListView.as_view(),name="franchiseenquiry_list"),
    path('franchiseenquiry_update/<int:pk>/',views.FranchiseEnquiryUpdateView.as_view(),name="franchiseenquiry_update"),
    path('franchiseenquiry_delete/<int:pk>/',views.FranchiseEnquiryDeleteView.as_view(),name="franchiseenquiry_delete"),
    path('franchiseenquiryajax/',views.FranchiseEnquiryDataTableAjaxView.as_view(),name="franchiseenquiryajax"),
    
    

]

