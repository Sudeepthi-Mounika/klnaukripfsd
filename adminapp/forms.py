from django import forms
from .models import UserAccount
from .models import StudentFeedback
class UserForm1(forms.ModelForm):
    class Meta:
        model = UserAccount
        fields = ['first_name', 'last_name', 'email', 'phonenumber', 'role']
class FeedbackForm(forms.ModelForm):
    class Meta:
        model = StudentFeedback
        fields = ['student_name','student_email','course_name','faculty_name','rating','comments']