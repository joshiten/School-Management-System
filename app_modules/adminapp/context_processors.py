# import requests
from app_modules.adminapp import models
from app_modules.userapp.models import ClassTiming

def global_data(request):
    try:
        users = models.Student.objects.all()
        message = models.Messages.objects.filter(to_user=request.user)
        unseen_message_count = models.Messages.objects.filter(to_user=request.user,is_seen=False).count()
    except:
        users = None
        message = None
        unseen_message_count = None
    try:
        user = request.user
        student_detail = models.Student.objects.get(user=user)
    except:
        student_detail = None
    try:
        basic_detail = models.BasicDetails.objects.first()
    except:
        basic_detail = None
        
    try:
        basic_images = models.BasicImages.objects.first()
    except:
        basic_images = None
        
    print(f' ==> [Line 7]: \033[38;2;235;71;118m[unseen_message_count]\033[0m({type(unseen_message_count).__name__}) = \033[38;2;186;183;242m{unseen_message_count}\033[0m')
    # print(f' ==> [Line 6]: \033[38;2;10;74;41m[message]\033[0m({type(message).__name__}) = \033[38;2;26;105;53m{message}\033[0m')
    class_timing = ClassTiming.objects.all()
    context = {
        'users':users,
        'unseen_message_count':unseen_message_count,
        'student_detail':student_detail,
        'basic_detail':basic_detail,
        'basic_images':basic_images,
        'class_timing':class_timing,
    }
    return context 

