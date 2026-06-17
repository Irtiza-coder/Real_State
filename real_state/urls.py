from tkinter.font import names

from django.urls import path
from django.views.generic import edit

from real_state.views import *
from django.conf.urls.static import static
from django.conf import settings

urlpatterns = [
    path('base/', basepage, name='base'),
    path('', home, name='home'),
    path('signup/',signup_view, name='signup'),
    path('login/', login_view, name='login'),
    path('property/', property, name='property'),
    path('search/', search_page, name='search'),
    path('detail/<int:pk>', detail, name='detail'),
    path('agencies/<int:pk>', show_agencies, name='agencydetails'),
    path('dash/', dash, name='dashbored'),
    path('addproperty/', add_property, name='addproperty' ),
    path ('da/',dashproperty,name="dash_properties"),
    path('editproperty/<int:property_id>/', edit_property, name='editproperty'),
    path('deleteproperty/<int:property_id>/', delete_property, name='deleteproperty'),
    path('delete-image/<int:image_id>/', delete_image, name='delete_image'),
    path('logout/', logout_view, name='logout'),
    path('agency/', agency, name='agency'),
    path('agent/', agent, name='agent'),
    path('agentprop',agentproperties, name='agentproperties'),
    path('agentform/',complete_agent_form,name='agent_form'),
    path('agencyprop/',agencyprop,name='agencyproperties'),
    path('addpropertyagent/',agentpropadd, name='addpropertyagent'),
    path('agentlist/',agentlist,name='agentlist'),
    path('agencyform/',complete_agency_form,name='agency_form'),
    path('proeprties/',property_view,name='property_view'),
    path('agency/edit-property/<int:property_id>/', edit_property_by_agency, name='edit_property_by_agency'),
    path('agent/edit-property/<int:property_id>/', edit_property_by_agent, name='edit_property_by_agent'),
    path("delete-agent/<int:pk>/", delete_agent, name="deleteagent"),


]+static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
