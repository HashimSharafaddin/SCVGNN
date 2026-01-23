from django import forms
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User
from django.core.exceptions import ValidationError


class ScanFileForm(forms.Form):
    contract_file = forms.FileField(
        label='Upload your contract file',
        widget=forms.FileInput(
            attrs={
                "class": "form-control",
                "accept": ".sol",
                "id": "formFile",
                "aria-describedby": "contractFileHelp",

            }
        ),
        required=False)  # Make this optional initially

    contract_input = forms.CharField(
        label='Paste your contract code here',
        widget=forms.Textarea(
            attrs={
                "class": "form-control app-code-input",
                "rows": 14,
                "id": "textarea",
                "placeholder": "Paste Solidity code here…",
                "spellcheck": "false",
                "autocomplete": "off",
            }
        ),
        required=False)  # Make this optional initially

    contract_name = forms.CharField(
        label='The name of contract',
        widget=forms.TextInput(
            attrs={
                "class": "form-control",
                "id": "usernameValidate",
                "placeholder": "e.g. MyToken",
                "autocomplete": "off",
            }
        ),
        required=True)

    def clean(self):
        cleaned_data = super().clean()
        contract_file = cleaned_data.get('contract_file')
        contract_input = cleaned_data.get('contract_input')

        if not contract_file and not contract_input:
            raise ValidationError(
                "Either upload a contract file or paste your contract code."
            )

        if contract_file and contract_input:
            raise ValidationError(
                "Please provide only one: either a contract file or contract code, not both."
            )

        return cleaned_data

# class ScanFileForm(forms.Form):
#     contract_file = forms.FileField(
#         label='Upload your contract file',
#         widget=forms.FileInput(
#             attrs={
#                 "class": "form-control",
#                 "accept": ".sol",
#                 "required": True,
#                 "id": "formFile",  # It's good to keep the ID consistent with your template
#             }
#         ),
#         validators=[])  # You can add custom validators here if needed
#
#     contract_input = forms.CharField(
#         label='Paste your contract code here',
#         widget=forms.Textarea(
#             attrs={
#                 "class": "form-control",
#                 "rows": 3,
#                 "id": "textarea",
#                 "placeholder": "Enter...",
#             }
#         ),
#         required=False)  # Make this optional
#
#     contract_name = forms.CharField(
#         label='The name of contract',
#         widget=forms.TextInput(
#             attrs={
#                 "class": "form-control",
#                 "id": "usernameValidate",
#             }
#         ),
#         required=True)