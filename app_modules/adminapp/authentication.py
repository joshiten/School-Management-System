from django.contrib.auth.backends import BaseBackend
from app_modules.adminapp.models import User
from django.db.models import Q


class EmailOrPhoneBackend(BaseBackend):
    def authenticate(self, request, username=None, password=None, **kwargs):
        if username:
            user = User.objects.filter(Q(username=username) | Q(phone=username)).first()
            if user and user.check_password(password):
                return user
        return None

    def get_user(self, user_id):
        try:
            return User.objects.get(pk=user_id)
        except User.DoesNotExist:
            return None