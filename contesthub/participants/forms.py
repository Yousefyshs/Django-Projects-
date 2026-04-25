from django import forms
from .models import Participant


class ParticipantForm(forms.ModelForm):
    class Meta:
        model = Participant
        fields = ["name", "email"]
        labels = {
            "name": "الاسم",
            "email": "البريد الإلكتروني",
        }

    def __init__(self, *args, competition=None, **kwargs):
        super().__init__(*args, **kwargs)
        self.competition = competition
        self.fields["name"].help_text = "اكتب اسمك الكامل."
        self.fields["email"].help_text = "سيتم استخدامه لتأكيد التسجيل."

    def clean_email(self):
        email = self.cleaned_data["email"]

        if self.competition and Participant.objects.filter(
            competition=self.competition,
            email__iexact=email,
        ).exists():
            raise forms.ValidationError("هذا البريد مسجل بالفعل في هذه المسابقة.")

        return email
