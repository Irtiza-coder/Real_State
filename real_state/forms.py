from django import forms
from django.contrib.auth.models import User
from real_state.models import Property,sign_up,Agent,Agency
from .widgets import MultipleFileField
PURPOSE_CHOICES = [
    ('sale', 'Sale'),
    ('rent', 'Rent'),
]
BEDROOM_CHOICES = [
        (1, '1'),
        (2, '2'),
        (3, '3'),
        (4, '4'),
        (5, '5'),
        (6, '6'),
        (7, '7'),
        (8, '8'),
        (9, '9'),
        (10, '10'),
        (11, '10+'),
    ]

AREA_UNIT_CHOICES = [
    ('marla', 'Marla'),
    ('sqft', 'Square Feet'),
    ('sqm', 'Square Meters'),
    ('kanal', 'Kanal'),
    ('gaz', 'Gaz'),
    ('acre', 'Acre'),
]

BATHROOM_CHOICES = [
        (1, '1'),
        (2, '2'),
        (3, '3'),
        (4, '4'),
        (5, '5'),
        (6, '6'),
        (7, '6+'),
    ]
CITY_CHOICES = [
    ('karachi', 'Karachi'),
    ('lahore', 'Lahore'),
    ('islamabad', 'Islamabad'),
    ('rawalpindi', 'Rawalpindi'),
    ('faisalabad', 'Faisalabad'),
    ('multan', 'Multan'),
    ('peshawar', 'Peshawar'),
    ('quetta', 'Quetta'),
    ('sialkot', 'Sialkot'),
    ('gujranwala', 'Gujranwala'),
    ('hyderabad', 'Hyderabad'),
    ('sukkur', 'Sukkur'),
    ('abbottabad', 'Abbottabad'),
    ('bahawalpur', 'Bahawalpur'),
    ('sargodha', 'Sargodha'),
    ('mirpur', 'Mirpur'),
    ('gilgit', 'Gilgit'),
    ('muzaffarabad', 'Muzaffarabad'),
    ('dera_ghazi_khan', 'Dera Ghazi Khan'),
    ('mardan', 'Mardan'),
]
PROPERTY_TYPE_CHOICES = [
    ('house', 'House'),
    ('apartment', 'Apartment'),
]
class PropertyForm(forms.ModelForm):
    class Meta:
        model = Property
        fields = [
            'title', 'location', 'area_size', 'price', 'description',
            'email', 'mobile_no', 'city', 'area_unit', 'purpose',
            'bedrooms', 'bathrooms', 'property_type', 'video'
        ]

        widgets = {
            'title': forms.TextInput(attrs={
                'class': 'form-control mt-2',
                'placeholder': 'Enter Property title',
                'required': True
            }),
            'location': forms.TextInput(attrs={
                'class': 'form-control mt-3',
                'placeholder': 'Enter location',
                'required': True
            }),
            'area_size': forms.NumberInput(attrs={
                'class': 'form-control',
                'placeholder': 'Enter area',
                'required': True
            }),
            'price': forms.NumberInput(attrs={
                'class': 'form-control',
                'placeholder': 'Enter Property Price',
                'required': True
            }),
            'description': forms.Textarea(attrs={
                'class': 'form-control',
                'placeholder': 'Enter Property Description',
                'rows': 8,
                'required': True
            }),
            'email': forms.EmailInput(attrs={
                'class': 'form-control mt-2',
                'style': 'width: 400px;',
                'placeholder': 'Enter Email',
                'required': True
            }),
            'mobile_no': forms.TextInput(attrs={
                'class': 'form-control mt-2',
                'style': 'width: 400px;',
                'placeholder': 'Enter Phone Number',
                'required': True
            }),
            'city': forms.Select(attrs={
                'class': 'form-control mt-2',
                'required': True
            }, choices=CITY_CHOICES),
            'area_unit': forms.Select(attrs={
                'class': 'form-select w-50',
                'required': True
            }, choices=AREA_UNIT_CHOICES),
        
            'purpose': forms.RadioSelect(
                attrs={'required': True},
                choices=PURPOSE_CHOICES
            ),
            'bedrooms': forms.RadioSelect(
                attrs={'required': True},
                choices=BEDROOM_CHOICES
            ),
            'bathrooms': forms.RadioSelect(
                attrs={'required': True},
                choices=BATHROOM_CHOICES
            ),
            'property_type': forms.RadioSelect(
                attrs={'required': True},
                choices=PROPERTY_TYPE_CHOICES
            ),
            'video': forms.URLInput(attrs={
                'placeholder': 'Enter URl',
                'class': 'form-control rounded-3 px-3 py-2 mt-2',
            }),
        }


class MultipleImageUploadForm(forms.Form):
    images = MultipleFileField(
        label='Select images',
        help_text='Hold Ctrl/Cmd to select multiple images',
    )

    # def clean_images(self):
    #     images = self.files.getlist('images')
    #     for image in images:
    #         if image.content_type not in ['image/jpeg', 'image/png']:
    #             raise forms.ValidationError("Only JPEG and PNG images are allowed.")
    #     return images


class save_login_info(forms.ModelForm):
    password = forms.CharField(
        widget=forms.PasswordInput(attrs={
            'placeholder': 'Enter password',
            'class': 'form-control password-field',
            'autocomplete': 'new-password'
        })),
    class Meta:
        model = sign_up
        fields = '__all__'

        widgets = {
            'fname': forms.TextInput(attrs={
                'placeholder': 'First Name',
                'class': 'form-control',
                'pattern': '[A-Za-z]+',
                'title': 'Letters only'
            }),
            'lname': forms.TextInput(attrs={
                'placeholder': 'Last Name',
                'class': 'form-control',
                'pattern': '[A-Za-z]+',
                'title': 'Letters only'
            }),
            'email': forms.EmailInput(attrs={
                'placeholder': 'Email',
                'class': 'form-control',
                'autocomplete': 'email'
            }),
        }
        error_messages = {
            'email': {
                'unique': "This email is already registered."
            }
        }



class LoginForm(forms.Form):
    email = forms.EmailField(
        widget=forms.EmailInput(attrs={
            'class': 'form-control',
            'placeholder': 'abc@example.com',
            'id': 'loginEmail'
        })
    )
    password = forms.CharField(
        widget=forms.PasswordInput(attrs={
            'class': 'form-control',
            'placeholder': 'Enter your password',
            'id': 'loginPassword'
        })
    )


class SearchForm(forms.Form):
    city = forms.ChoiceField(choices=CITY_CHOICES, required=False, widget=forms.Select(attrs={'class': 'form-select select2'}))
    location = forms.CharField(max_length=100, required=False, widget=forms.TextInput(attrs={'class': 'form-control'}))
    property_type = forms.ChoiceField(choices=PROPERTY_TYPE_CHOICES, widget=forms.Select(attrs={'class': 'form-select'}))
    status = forms.ChoiceField(choices=PURPOSE_CHOICES, widget=forms.Select(attrs={'class': 'form-select'}))
    price_limit = forms.IntegerField(required=False, widget=forms.NumberInput(attrs={'class': 'form-control'}))

class AgentForm(forms.ModelForm):
    agency = forms.CharField(
        label='Agency Name',
        widget=forms.TextInput(attrs={
            'class': 'form-control',
            'list': 'agencyOptions',
            'placeholder': 'Type or select your agency',
            'autocomplete': 'off',
        })
    )
    class Meta:
        model = Agent
        fields = ['agency', 'phone', 'profile_picture']
        widgets = {
            'phone': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Enter 11-digit phone number'
            }),
            'profile_picture': forms.ClearableFileInput(attrs={
                'class': 'form-control',
                'accept': 'image/png, image/jpeg'
            }),
        }

    def clean_agency(self):
        agency_name = self.cleaned_data['agency']
        try:
            agency = Agency.objects.get(Agency_name=agency_name)
        except Agency.DoesNotExist:
            raise forms.ValidationError("This agency is not registered. Please contact the agency or sign up as an agency first.")
        return agency


class AgencyForm(forms.ModelForm):
    class Meta:
        model = Agency
        fields = ['Agency_name', 'logo', 'city', 'location', 'phone','description']
        widgets = {
            'Agency_name': forms.TextInput(attrs={'required': True , 'class':'form-control' , 'placeholder': 'Enter Agency Name'}),
            'location': forms.TextInput(attrs={'required': True , 'class':'form-control', "placeholder": "Enter Agency Location"}),
            'phone': forms.TextInput(attrs={'required': True, 'placeholder': 'Enter 11-digit phone number', 'class':'form-control'}),
            'city': forms.Select(choices=CITY_CHOICES,attrs={'required': True , 'class':'form-control'}),
            'description': forms.Textarea(attrs={'class': 'form-control'}),
        }