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
            "prize",
            "image",
            "start_date",
            "end_date",
            "is_active",
        )
        labels = {
            "title": "عنوان المسابقة",
            "description": "وصف المسابقة",
            "conditions": "الشروط",
            "prize": "الجائزة",
            "image": "صورة المسابقة",
            "start_date": "تاريخ البداية",
            "end_date": "تاريخ النهاية",
            "is_active": "المسابقة مفعلة",
        }

    def clean(self):
        cleaned_data = super().clean()
        start_date = cleaned_data.get("start_date")
        end_date = cleaned_data.get("end_date")

        if start_date and end_date and end_date < start_date:
            raise forms.ValidationError("يجب أن يكون تاريخ النهاية بعد تاريخ البداية.")

        return cleaned_data
