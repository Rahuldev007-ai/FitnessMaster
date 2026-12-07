from django import forms
from django.contrib import admin

from .models import Admin


class AdminForm(forms.ModelForm):
    """Form for creating and updating Admin records with masked password input."""

    password = forms.CharField(
        widget=forms.PasswordInput(render_value=False),
        required=False,
        help_text='Enter a password (stored hashed). Leave blank when editing to keep the existing password.',
    )

    class Meta:
        model = Admin
        fields = ('username', 'password', 'email')

    def clean_password(self):
        password = self.cleaned_data.get('password')
        if not password:
            if self.instance and self.instance.pk:
                return self.instance.password
            raise forms.ValidationError('Password is required.')
        return password


@admin.register(Admin)
class AdminModelAdmin(admin.ModelAdmin):
    form = AdminForm
    list_display = ('username', 'email')
    search_fields = ('username', 'email')
