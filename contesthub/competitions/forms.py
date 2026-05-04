from django import forms

from .models import Competition


class CompetitionForm(forms.ModelForm):
    start_date = forms.DateField(widget=forms.DateInput(attrs={"type": "date"}))
    end_date = forms.DateField(widget=forms.DateInput(attrs={"type": "date"}))

    class Meta:
        model = Competition
        fields = (
            "title",
            "description",
            "conditions",
            "rules",
            "submission_type",
            "prize",
            "prizes",
            "image",
            "start_date",
            "end_date",
            "status",
        )
        labels = {
            "title": "عنوان المسابقة",
            "description": "وصف المسابقة",
            "conditions": "الشروط",
            "rules": "القواعد",
            "submission_type": "نوع المشاركة",
            "prize": "الجائزة",
            "prizes": "تفاصيل الجوائز",
            "image": "صورة المسابقة",
            "start_date": "تاريخ البداية",
            "end_date": "تاريخ النهاية",
            "status": "الحالة",
        }

    def clean(self):
        cleaned_data = super().clean()
        start_date = cleaned_data.get("start_date")
        end_date = cleaned_data.get("end_date")

        if start_date and end_date and end_date < start_date:
            raise forms.ValidationError("يجب أن يكون تاريخ النهاية بعد تاريخ البداية.")

        return cleaned_data

    def save(self, commit=True):
        competition = super().save(commit=False)
        competition.is_active = competition.status == Competition.Status.ACTIVE
        if commit:
            competition.save()
        return competition
