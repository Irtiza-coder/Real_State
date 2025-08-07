from django.contrib import admin
from real_state.models import Property,sign_up,PropertyImage,Agent,Agency
from django.utils.html import format_html,format_html_join
from django.utils.safestring import mark_safe
from django.urls import reverse
from urllib.parse import urlencode

@admin.register(Property)
class property(admin.ModelAdmin):
    readonly_fields = ('show_images',)
    list_display = ('purpose', 'email', "city", "title","price","area_size","mobile_no")
    list_filter = ('city', 'purpose', 'key', 'key_agent__agency')
    search_fields = ('title', 'email', 'city')
    ordering = ('-id',)

    # def thumbnail_preview(self, obj):
    #     # Get the first image related to this property
    #     image = obj.images.first()
    #     if image and image.image:
    #         return format_html('<img src="{}" width="100" height="60" />', image.image.url)
    #     return "No Image"
    #
    # thumbnail_preview.short_description = 'Image Preview'

    # def image_urls(self, obj):
    #     images = obj.images.all()
    #     if not images:
    #         return "No images available"
    #
    #     return format_html_join(
    #          mark_safe('<br>'),
    #         '{}',
    #         ((image.image.url,) for image in images)
    #     )
    #
    # image_urls.short_description = 'Image URLs'

    def show_images(self, obj):
        images = obj.images.all()  # 'images' is the related_name
        if not images:
            return "No images"
        html = "<b>Property images:</b> <br>"
        for image in images:
            html += format_html('<img src="{}" width="150" style="margin:5px;" />', image.image.url)
        return format_html(html)

    show_images.short_description = 'Property Images'

@admin.register(sign_up)
class SignUpAdmin(admin.ModelAdmin):
    list_display = ('fname', 'email','role', 'property_count_link')
    search_fields = ('fname', 'email')  # ✅ enable search
    ordering = ('fname',)  # A-Z order

    # def property_count(self, obj):
    #     return obj.properties.count()  # ✅ use the reverse relation name
    #
    # property_count.short_description = 'Total Properties'

    def property_count_link(self, obj):
        count = obj.properties.count()  # related_name='properties'
        url = (
                reverse('admin:real_state_property_changelist')
                + f'?key__id__exact={obj.id}'
        )
        return format_html('<a href="{}">{}</a>', url, count)

    property_count_link.short_description = 'Total Properties'


@admin.register(PropertyImage)
class PropertyImageAdmin(admin.ModelAdmin):
    list_display = ('property_ID', 'image')
    list_filter = ('property',)

    def property_ID(self, obj):
        return f"{obj.property.id}"  # or any currency format you want

    property_ID.short_description = 'Property ID'


    # def image_preview(self, obj):
    #     if obj.image:
    #         return format_html('<img src="{}" width="100" height="60" />', obj.image.url)
    #     return "No Image"

    # image_preview.short_description = 'Preview'

@admin.register(Agent)
class AgentAdmin(admin.ModelAdmin):
    list_display = ('First_name','Email' ,'agency_name','property_count_link')

    def property_count_link(self, obj):
        count = obj.agent_properties.count()  # related_name='properties'
        url = (
                reverse('admin:real_state_property_changelist')
                + f'?key_agent__id__exact={obj.id}'

        )
        return format_html('<a href="{}">{}</a>', url, count)

    def agency_name(self, obj):
        return obj.agency.Agency_name

    def First_name(self, obj):
        return obj.user.fname

    def Email(self, obj):
        return obj.user.email

    property_count_link.short_description = 'Total Properties'
    Email.short_description = 'Email'
    First_name.short_description = 'First Name'


@admin.register(Agency)
class AgentAdmin(admin.ModelAdmin):
    list_display = ('Agency_name','city' ,'property_count_link','total_agents_link')

    def property_count_link(self, obj):
        count = Property.objects.filter(key_agent__agency=obj).count()

        # Build URL to filtered property list
        url = (
            reverse('admin:real_state_property_changelist')
            + f'?key_agent__agency__id__exact={obj.id}'
        )

        return format_html('<a href="{}">{}</a>', url, count)

    property_count_link.short_description = 'Total Properties'

    def total_agents_link(self, obj):
        count = Agent.objects.filter(agency=obj).count()
        url = (
                reverse('admin:real_state_agent_changelist')
                + "?"
                + urlencode({'agency__id__exact': obj.id})
        )
        return format_html('<a href="{}">{}</a>', url, count)

    total_agents_link.short_description = "Total Agents"