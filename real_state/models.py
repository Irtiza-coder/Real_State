from django.contrib.auth.models import User
from django.db import models
from django.conf import settings
from django.core.exceptions import ValidationError
from django.core.validators import MinValueValidator,MinLengthValidator, RegexValidator


def validate_phone(value):
    if len(value) != 11:
        raise ValidationError("Phone number must be exactly 11 digits")
    if not value.isdigit():
        raise ValidationError("Phone number can only contain digits")


class Property(models.Model):
    key = models.ForeignKey("sign_up", on_delete=models.CASCADE ,related_name='properties')
    key_agent = models.ForeignKey("Agent", on_delete=models.SET_NULL, null=True, blank=True,
                                       related_name='agent_properties')
    title = models.CharField(max_length=100 )
    city = models.CharField(max_length=100)
    location = models.CharField(max_length=100)
    purpose = models.CharField(
        max_length=10,
        default='sale'
    )
    property_type = models.CharField(
                               max_length=10,
                               default='sale'
                               )
    description = models.TextField(
        verbose_name="Property Description",
        help_text="Detailed description of the property features and amenities"
    )
    price = models.FloatField(
        validators=[MinValueValidator(0.01)]
    )
    bedrooms = models.PositiveIntegerField(
        verbose_name="Number of Bedrooms"
    )
    bathrooms = models.PositiveIntegerField(

        verbose_name="Number of Bathrooms"
    )
    area_size = models.FloatField(
        validators=[MinValueValidator(0.1)],
        verbose_name="Area Size"
    )
    area_unit = models.CharField(
        max_length=10,
        default='sqft',
        verbose_name="Area Unit"
    )
    email = models.EmailField(max_length=100)
    mobile_no = models.CharField(
        max_length=11,
        validators=[validate_phone],
        help_text="Enter 11 Digit Number"
    )
    video = models.URLField()

    def embed_url(self):
        if "watch?v=" in self.video:
            video_id = self.video.split("watch?v=")[-1].split("&")[0]
        elif "youtu.be/" in self.video:
            video_id = self.video.split("youtu.be/")[-1].split("?")[0]
        elif "youtube.com/shorts/" in self.video:
            video_id = self.video.split("youtube.com/shorts/")[-1].split("?")[0]
        else:
            return ""

        # Add autoplay, mute, loop, and playlist for looping
        return f"https://www.youtube.com/embed/{video_id}?autoplay=1&mute=1&loop=1&playlist={video_id}"

    def __str__(self):
        return f"{self.title} - {self.city}"

    class Meta:
        verbose_name_plural = "Properties"
        ordering = ['-id']



class PropertyImage(models.Model):
    property = models.ForeignKey(Property, on_delete=models.CASCADE, related_name='images')
    image = models.ImageField(upload_to='property_images/')
    uploaded_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.property.key.email} — {self.image.name}"


class sign_up (models.Model):
    ROLE_CHOICES = [
        ('user', 'Normal User'),
        ('agent', 'Agent'),
        ('agency', 'Agency'),
    ]
    role = models.CharField(max_length=10, choices=ROLE_CHOICES, default='user')
    fname = models.CharField(
        max_length=255,
        validators=[
            RegexValidator(
                regex='^[a-zA-Z]*$',
                message='First name should only contain letters',
                code='invalid_first_name'
            )
        ]
    )
    lname = models.CharField(
        max_length=255,
        validators=[
            RegexValidator(
                regex='^[a-zA-Z]*$',
                message='Last name should only contain letters',
                code='invalid_last_name'
            )
        ]
    )
    email = models.EmailField(
        max_length=255,
        unique=True,  # Ensures email is unique in database
    )
    password = models.CharField(
        max_length=255,
        validators=[
            MinLengthValidator(8, message="Password must be at least 8 characters long"),
            RegexValidator(
                regex='^(?=.*[A-Z])(?=.*[!@#$&*])(?=.*[0-9]).*$',
                message='Password must contain at least one uppercase letter, one number and one special character',
                code='invalid_password'
            )
        ]
    )
    def __str__(self):
        return f"{self.fname} {self.lname}"

    def clean(self):
        if self.password == self.fname or self.password == self.lname:
            raise ValidationError("Password cannot be same as your name")

    def save(self, *args, **kwargs):
        self.full_clean()
        super().save(*args, **kwargs)



class Agency(models.Model):
    user = models.OneToOneField(sign_up, on_delete=models.CASCADE)
    Agency_name = models.CharField(max_length=255)
    logo = models.ImageField(upload_to='Agency_Logos/')
    city = models.CharField(max_length=255)
    location = models.CharField(max_length=255)
    description = models.TextField(
        verbose_name="Agency Description",
        help_text="Detailed description of the Agency features "
    )
    phone =models.CharField(
        max_length=11,
        validators=[validate_phone],
        help_text="Enter 11 Digit Number"
    )
    def __str__(self):
        return self.Agency_name

class Agent(models.Model):
    user = models.OneToOneField(sign_up, on_delete=models.CASCADE)
    agency = models.ForeignKey(Agency, on_delete=models.CASCADE, related_name='agents')
    phone = models.CharField(
        max_length=11,
        validators=[validate_phone],
        help_text="Enter 11 Digit Number"
    )
    profile_picture = models.ImageField(upload_to='agent_profiles/', null=True, blank=True)

    def __str__(self):
        return f"{self.user.fname} {self.user.lname} - {self.agency.Agency_name}"

    def delete(self, *args, **kwargs):
        self.user.delete()  # delete associated sign_up user
        super().delete(*args, **kwargs)
