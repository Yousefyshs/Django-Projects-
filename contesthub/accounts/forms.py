from django import forms
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User

from .models import UserProfile


class SignUpForm(UserCreationForm):
    email = forms.EmailField(required=True)

    class Meta:
        model = User
        fields = ("username", "email", "password1", "password2")
        labels = {
            "username": "اسم المستخدم",
            "email": "البريد الإلكتروني",
            "password1": "كلمة المرور",
            "password2": "تأكيد كلمة المرور",
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields["username"].help_text = "اكتب اسم مستخدم فريدًا."
        self.fields["email"].help_text = "سيُستخدم هذا البريد للتواصل."
        self.fields["password1"].help_text = "اختر كلمة مرور قوية."
        self.fields["password2"].help_text = "أعد كتابة كلمة المرور نفسها للتأكيد."


class RoleSelectionForm(forms.Form):
    role = forms.ChoiceField(
        choices=[
            (UserProfile.Role.PARTICIPANT, "المشارك"),
            (UserProfile.Role.ORGANIZER, "المسؤول"),
        ],
        label="نوع المستخدم",
        widget=forms.RadioSelect,
    )
