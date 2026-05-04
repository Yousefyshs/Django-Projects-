from django import forms
from .models import Participant, Submission, Suggestion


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


class SubmissionForm(forms.ModelForm):
    class Meta:
        model = Submission
        fields = ["submission_text", "submission_file", "external_link"]
        labels = {
            "submission_text": "نص المشاركة",
            "submission_file": "ملف المشاركة",
            "external_link": "رابط خارجي",
        }

    def __init__(self, *args, competition=None, **kwargs):
        super().__init__(*args, **kwargs)
        self.competition = competition

    def clean(self):
        cleaned_data = super().clean()
        submission_text = cleaned_data.get("submission_text")
        submission_file = cleaned_data.get("submission_file")
        external_link = cleaned_data.get("external_link")

        if not any([submission_text, submission_file, external_link]):
            raise forms.ValidationError("أدخل نصًا أو أرفق ملفًا أو أضف رابطًا خارجيًا.")

        if self.competition:
            submission_type = self.competition.submission_type
            if submission_type == "text" and not submission_text:
                raise forms.ValidationError("هذه المسابقة تتطلب مشاركة نصية.")
            if submission_type in {"image", "video", "file"} and not submission_file:
                raise forms.ValidationError("هذه المسابقة تتطلب رفع ملف.")

        return cleaned_data


class SuggestionForm(forms.ModelForm):
    class Meta:
        model = Suggestion
        fields = ["content"]
        labels = {"content": "الاقتراح أو الملاحظة"}
        widgets = {
            "content": forms.Textarea(attrs={"rows": 5}),
        }
