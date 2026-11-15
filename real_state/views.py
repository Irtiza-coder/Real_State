# from django.contrib.auth.models import User
from django.shortcuts import render,redirect
from real_state.forms import *
from django.contrib import messages
from django.contrib.auth.hashers import check_password
from real_state.models import sign_up,Property,PropertyImage
from django.shortcuts import get_object_or_404
from django.core.exceptions import PermissionDenied
from django.core.paginator import Paginator
from django.core.mail import send_mail
from django.http import JsonResponse, HttpResponseNotAllowed,HttpResponseForbidden

def basepage(req):
    return render(req, 'real_state/base.html')


def home(req):
    properties = Property.objects.all()[:6]  # or whatever your logic is
    agencies = Agency.objects.all()[:8]  # show top 8
    return render(req, 'real_state/home.html', {
        'properties': properties,
        'agencies': agencies
    })

def signup_view(request):
    if request.method == 'POST':
        form = save_login_info(request.POST)
        if form.is_valid():
            user = form.save()
            # send_confirmation_email(user.email, user.fname)
            return redirect('login')
    else:
        form = save_login_info()

    return render(request, 'real_state/signup_page.html', {'form': form})


def login_view(request):
    if request.method == 'POST':
        form = LoginForm(request.POST)

        if form.is_valid():
            email = form.cleaned_data['email']
            password = form.cleaned_data['password']
            role = request.POST.get('role')  # get selected role from radio buttons

            try:
                user = sign_up.objects.get(email=email)

                if user.password != password:
                    form.add_error('password', 'Incorrect password')
                elif user.role != role:
                    form.add_error('email', f"You are not registered as a {role.capitalize()}.")
                else:
                    # Successful login
                    request.session['user_id'] = user.id

                    # Redirect based on role
                    if role == 'agent':
                        return redirect('agent_form')
                        return redirect('agent')

                    elif role == 'agency':
                        return redirect('agency_form')
                        return redirect('agency')
                    else:
                        return redirect('dashbored')  # for normal use

            except sign_up.DoesNotExist:
                form.add_error('email', 'Email not registered')

    else:
        form = LoginForm()

    return render(request, 'real_state/Login_page.html', {'form': form})


def property(req):
    properties = Property.objects.all()
    return render(req, 'real_state/properties.html', {'properties':properties})


def property_view(request):
    properties = Property.objects.all()

    agency_id = request.GET.get('agency_id')
    purpose = request.GET.get('purpose')

    if agency_id:
        agent_ids = Agent.objects.filter(agency_id=agency_id).values_list('id', flat=True)
        properties = properties.filter(key_agent_id__in=agent_ids)

    if purpose:
        properties = properties.filter(purpose__iexact=purpose)

    return render(request, 'real_state/property_view.html', {'properties': properties})


def search_page(request):
    featured_properties = Property.objects.all()[:6]

    city = request.GET.get('city', '').strip()
    location = request.GET.get('location', '').strip()
    property_type = request.GET.get('property_type', '').strip()
    purpose = request.GET.get('purpose', '').strip()
    price = request.GET.get('price', '').strip()

    properties = Property.objects.all()

    if city:
        properties = properties.filter(city__iexact=city)
    if location:
        properties = properties.filter(location__icontains=location)
    if property_type:
        properties = properties.filter(property_type__iexact=property_type)

    if purpose:  # Using 'purpose' instead of 'status'
        properties = properties.filter(purpose__iexact=purpose)
    if price:
        try:
            properties = properties.filter(price__lte=float(price))
        except ValueError:
            pass
    # If no filters applied, return empty queryset
    if not city and not location and not property_type and not purpose and not price:
        properties = Property.objects.none()

    return render(request, 'real_state/Search_page.html', {
        'properties': properties,
        'featured_properties': featured_properties
    })

def detail(req,pk):
    properties = get_object_or_404(Property, pk=pk)
    property = Property.objects.all()[:6]
    return render(req, 'real_state/Details.html',{'properties':properties , 'property':property})

def show_agencies(request, pk):
    agency = get_object_or_404(Agency, pk=pk)

    # Get all agents working in this agency
    agents = Agent.objects.filter(agency=agency)

    # Get all properties listed by agents of this agency
    properties = Property.objects.filter(key_agent__in=agents)

    # Count by purpose
    sale_count = properties.filter(purpose='sale').count()
    rent_count = properties.filter(purpose='rent').count()

    # Count by property type (you can adjust types as needed)
    property_type_counts = {
        'Apartment': properties.filter(property_type='Apartment').count(),
        'House': properties.filter(property_type='House').count(),
    }

    context = {
        'agency': agency,
        'agents': agents,
        'properties': properties,
        'sale_count': sale_count,
        'rent_count': rent_count,
        'property_type_counts': property_type_counts,
    }

    return render(request, 'real_state/agencydetails.html', context)

def dash(req):
    user_id = req.session.get('user_id')
    if not user_id:
        return redirect('login')
    user = sign_up.objects.get(id=user_id)
    property_count = user.properties.count()
    return render(req, 'real_state/basedash.html', {'user': user , 'property_count': property_count})


# def add_property(request):
#     user_id = request.session.get('user_id')
#     if not user_id:
#         return redirect('login')
#
#     user = sign_up.objects.get(id=user_id)
#     if request.method == 'POST':
#         form = PropertyForm(request.POST)
#         image_form = MultipleImageUploadForm(request.POST, request.FILES)
#         files = request.FILES.getlist('images')
#
#         if form.is_valid():
#             property=form.save(commit=False)
#             property.key=user
#             property.save()
#
#             for f in files:
#                 PropertyImage.objects.create(property=property, image=f)
#             return redirect('dashbored')
#         else:
#             print(form.errors)
#             messages.error(request, "Please correct the errors below.")
#     else:
#         form = PropertyForm()
#         image_form = MultipleImageUploadForm()
#
#     return render(request, 'real_state/addproperty.html', {'form': form ,'user': user,  'image_form': image_form })

# def add_property(request):
#     user_id = request.session.get('user_id')
#     if not user_id:
#         return redirect('login')
#
#     user = sign_up.objects.get(id=user_id)
#
#     try:
#         agent = user.agent  # Check if user is an agent
#     except:
#         agent = None
#
#     if request.method == 'POST':
#         form = PropertyForm(request.POST)
#         image_form = MultipleImageUploadForm(request.POST, request.FILES)
#         files = request.FILES.getlist('images')
#
#         if form.is_valid():
#             property = form.save(commit=False)
#             property.key = user  # always set the user
#
#             if agent:
#                 property.key_agent = agent  # set the agent too
#
#             property.save()
#
#             for f in files:
#                 PropertyImage.objects.create(property=property, image=f)
#
#             return redirect('dashbored')
#         else:
#             print(form.errors)
#             messages.error(request, "Please correct the errors below.")
#     else:
#         form = PropertyForm()
#         image_form = MultipleImageUploadForm()
#
#     return render(request, 'real_state/addproperty.html', {
#         'form': form,
#         'user': user,
#         'image_form': image_form
#     })


def dashproperty(req):
    user_id = req.session.get('user_id')
    if not user_id:
        return redirect('login')

    user = sign_up.objects.get(id=user_id)
    proper = Property.objects.filter(key_id=user_id)
    properties= Property.objects.filter(key=user)
    return render(req,'real_state/dashproperties.html' ,{'properties':properties ,'user': user, 'proper': proper})

# add for agent
def add_property_agent(request):
    user_id = request.session.get('user_id')
    if not user_id:
        return redirect('login')

    user = sign_up.objects.get(id=user_id)

    try:
        agent = Agent.objects.get(user=user)
    except Agent.DoesNotExist:
        return HttpResponseForbidden("You are not registered as an agent.")

    if request.method == 'POST':
        form = PropertyForm(request.POST)
        image_form = MultipleImageUploadForm(request.POST, request.FILES)
        files = request.FILES.getlist('images')

        if form.is_valid():
            property = form.save(commit=False)
            property.key = user            # Link to sign_up user
            property.key_agent = agent     # Link to agent profile
            property.save()

            for f in files:
                PropertyImage.objects.create(property=property, image=f)
            return redirect('agent_dashboard')  # Use appropriate redirect
        else:
            print(form.errors)
            messages.error(request, "Please correct the errors below.")
    else:
        form = PropertyForm()
        image_form = MultipleImageUploadForm()

    return render(request, 'real_state/addproper.html', {
        'form': form,
        'user': user,
        'image_form': image_form
    })


#for normal user
def add_property(request):
    user_id = request.session.get('user_id')
    if not user_id:
        return redirect('login')

    user = sign_up.objects.get(id=user_id)
    if request.method == 'POST':
        form = PropertyForm(request.POST)
        image_form = MultipleImageUploadForm(request.POST, request.FILES)
        files = request.FILES.getlist('images')

        if form.is_valid():
            property = form.save(commit=False)
            property.key = user
            property.save()

            for f in files:
                PropertyImage.objects.create(property=property, image=f)
            return redirect('dashbored')
        else:
            print(form.errors)
            messages.error(request, "Please correct the errors below.")
    else:
        form = PropertyForm()
        image_form = MultipleImageUploadForm()

    return render(request, 'real_state/addproperty.html', {'form': form, 'user': user, 'image_form': image_form})


#  normal user code
def edit_property(request, property_id):
    property = Property.objects.get(id=property_id)
    user_id = request.session.get('user_id')
    user = get_object_or_404(sign_up, id=user_id)

    if property.key.id != user_id:
        return HttpResponseForbidden("403 Forbidden: You don't have permission to access this property.")

    if request.method == 'POST':
        form = PropertyForm(request.POST, request.FILES, instance=property)
        if form.is_valid():
            form.save()

            images = request.FILES.getlist('images')
            for image in images:
                PropertyImage.objects.create(property=property, image=image)

            delete_ids = request.POST.get('delete_image_ids', '')
            if delete_ids:
                for img_id in delete_ids.split(','):
                    PropertyImage.objects.filter(id=img_id, property=property).delete()

            return redirect('dash_properties')
    else:
        form = PropertyForm(instance=property)

    return render(request, 'real_state/addproperty.html', {
        'form': form,
        'editing': True,
        'property': property,
        'user': user
    })

# def edit_property(request, property_id):
#     property = Property.objects.get(id=property_id)
#     user_id = request.session.get('user_id')
#     user = get_object_or_404(sign_up, id=user_id)
#
#     if property.key.id != user_id:
#         # Or if the user is an agency who owns the agent of this property
#         try:
#             agency = Agency.objects.get(user=user)
#             if property.key.agency != agency:
#                 return HttpResponseForbidden("403 Forbidden: You don't have permission to access this property.")
#         except Agency.DoesNotExist:
#             return HttpResponseForbidden("403 Forbidden: You don't have permission to access this property.")
#
#     if request.method == 'POST':
#         form = PropertyForm(request.POST, request.FILES, instance=property)
#         if form.is_valid():
#             form.save()
#
#             images = request.FILES.getlist('images')
#             for image in images:
#                 PropertyImage.objects.create(property=property, image=image)
#
#             delete_ids = request.POST.get('delete_image_ids', '')
#             if delete_ids:
#                 for img_id in delete_ids.split(','):
#                     PropertyImage.objects.filter(id=img_id, property=property).delete()
#
#             return redirect('dash_properties')
#     else:
#         form = PropertyForm(instance=property)
#
#     return render(request, 'real_state/addproperty.html', {
#         'form': form,
#         'editing': True,
#         'property': property,
#         'user': user
#     })


def edit_property_by_agency(request, property_id):
    property = get_object_or_404(Property, id=property_id)
    user_id = request.session.get('user_id')
    user = get_object_or_404(sign_up, id=user_id)

    # Make sure logged-in user is an agency
    try:
        agency = user.agency
    except:
        return HttpResponseForbidden("Only agency accounts can access this page.")

    # Make sure this property belongs to an agent of this agency
    if property.key_agent.agency != agency:
        return HttpResponseForbidden("403 Forbidden: You don't have permission to edit this property.")

    agent = property.key_agent

    if request.method == 'POST':
        form = PropertyForm(request.POST, request.FILES, instance=property)
        if form.is_valid():
            form.save()

            # Upload new images
            images = request.FILES.getlist('images')
            for image in images:
                PropertyImage.objects.create(property=property, image=image)

            # Delete selected images
            delete_ids = request.POST.get('delete_image_ids', '')
            if delete_ids:
                for img_id in delete_ids.split(','):
                    PropertyImage.objects.filter(id=img_id, property=property).delete()

            return redirect('agencyproperties')  # <-- change to your actual URL name
    else:
        form = PropertyForm(instance=property)

    return render(request, 'real_state/agency_agent/editagency.html', {
        'form': form,
        'editing': True,
        'property': property,
        'user': user,
        'agency': agency,
        'agent': agent,
    })



def edit_property_by_agent(request, property_id):
    property = get_object_or_404(Property, id=property_id)
    user_id = request.session.get('user_id')
    user = get_object_or_404(sign_up, id=user_id)

    # Make sure logged-in user is an agent
    try:
        agent = user.agent
    except:
        return HttpResponseForbidden("Only agent accounts can access this page.")

    # Make sure this property belongs to this agent
    if property.key_agent != agent:
        return HttpResponseForbidden("403 Forbidden: You don't have permission to edit this property.")

    if request.method == 'POST':
        form = PropertyForm(request.POST, request.FILES, instance=property)
        if form.is_valid():
            form.save()

            images = request.FILES.getlist('images')
            for image in images:
                PropertyImage.objects.create(property=property, image=image)

            delete_ids = request.POST.get('delete_image_ids', '')
            if delete_ids:
                for img_id in delete_ids.split(','):
                    PropertyImage.objects.filter(id=img_id, property=property).delete()

            return redirect('agentproperties')  # <-- your agent dashboard URL
    else:
        form = PropertyForm(instance=property)

    # return render(request, 'real_state/agency_agent/addproper.html', {
    #     'form': form,
    #     'editing': True,
    #     'property': property,
    #     'user': user,
    #     'agent': agent,  # Add this
    #     'agency': agent.agency
    # })
    return render(request, 'real_state/agency_agent/addproper.html', {
        'form': form,
        'editing': True,
        'property': property,
        'user': user,
        'agent': agent,
        'agency': agency,
    })


def delete_property(request, property_id):
    if 'user_id' not in request.session:
        messages.error(request, "You must be logged in.")
        return redirect('login')

    user = get_object_or_404(sign_up, id=request.session['user_id'])
    property = get_object_or_404(Property, id=property_id)

    # Try checking if user is an agent
    try:
        agent = Agent.objects.get(user=user)
        if property.key_agent == agent:
            property.delete()
            messages.success(request, "Property deleted successfully.")
            return redirect('agentproperties')
    except Agent.DoesNotExist:
        agent = None

    # Try checking if user is an agency
    try:
        agency = Agency.objects.get(user=user)
        if property.key_agent and property.key_agent.agency == agency:
            property.delete()
            messages.success(request, "Property deleted successfully.")
            return redirect('agencyproperties')
    except Agency.DoesNotExist:
        agency = None

    # If not an agent or agency, assume normal user
    if property.key == user:
        property.delete()
        messages.success(request, "Property deleted successfully.")
        return redirect('dash_properties')

    return HttpResponseForbidden("You are not authorized to delete this property.")

# def send_confirmation_email(user_email, user_name):
#     subject = 'Welcome to Real Estate Site'
#     message = f"Hello {user_name},\n\nThanks for creating an account on our platform."
#     from_email = 'your_email@gmail.com'
#     recipient_list = [user_email]
#
#     send_mail(subject, message, from_email, recipient_list)



def logout_view(request):
    request.session.flush()  # Clears the session
    return redirect('login')  # Redirects to login page

def delete_image(request, image_id):
    if request.method == 'DELETE':
        try:
            image = PropertyImage.objects.get(id=image_id)
            image.delete()
            return JsonResponse({'success': True})
        except PropertyImage.DoesNotExist:
            return JsonResponse({'error': 'Image not found'}, status=404)
    return HttpResponseNotAllowed(['DELETE'])


def agent(req):
    user_id = req.session.get('user_id')
    if not user_id:
        return redirect('login')

    user = get_object_or_404(sign_up, id=user_id)
    agent = get_object_or_404(Agent, user=user)

    # Count properties assigned to this agent
    property_count = Property.objects.filter(key_agent=agent).count()

    context = {
        'user': user,
        'agent': agent,
        'property_count': property_count,
    }
    return render(req, 'real_state/agency_agent/agent.html',context)

def agentproperties(request):
    user_id = request.session.get('user_id')
    if not user_id:
        return redirect('login')

    user = get_object_or_404(sign_up, id=user_id)
    agent = get_object_or_404(Agent, user=user)

    # Get all properties listed by this agent
    properties = Property.objects.filter(key_agent=agent).order_by('-id')

    context = {
        'user': user,
        'agent': agent,
        'properties': properties,
        'agent_profile_picture': agent.profile_picture.url if agent.profile_picture else None,
    }

    return render(request, 'real_state/agency_agent/agentproperties.html', context)



def agency(request):
    user_id = request.session.get('user_id')
    if not user_id:
        return redirect('login')
    user = get_object_or_404(sign_up, id=user_id)
    agency = get_object_or_404(Agency, user=user)

    agents = Agent.objects.filter(agency=agency)
    agent_count = agents.count()

    agents = Agent.objects.filter(agency=agency)
    properties = Property.objects.filter(key_agent__in=agents)

    context = {
        'user': user,  # contains fname, lname
        'agency': agency,  # contains Agency_names
        'property_count': properties.count(),
        'agency_logo': agency.logo.url if agency.logo else None,
        'rent_count': properties.filter(purpose='rent').count(),
        'sale_count': properties.filter(purpose='sale').count(),
        'agent_count': agent_count,
    }
    return render(request, 'real_state/agency_agent/agency.html', context)

def delete_agent(request,pk):
    user_id = request.session.get('user_id')
    if not user_id:
        return redirect('login')
    agency = get_object_or_404(Agency, user_id=user_id)
    agent = get_object_or_404(Agent, id=pk)

    if agent.agency_id != agency.id:
        return HttpResponseForbidden("You are not allowed to delete this agent.")

    agent.delete()
    messages.success(request, "Agent deleted successfully.")
    return redirect("agentlist")


def agencyprop(request):
    user_id = request.session.get('user_id')
    if not user_id:
        return redirect('login')
    user = get_object_or_404(sign_up, id=user_id)
    agency = get_object_or_404(Agency, user=user)

    # Get all agents under this agency
    agents = Agent.objects.filter(agency=agency)

    # ✅ Filter properties added by those agents
    properties = Property.objects.filter(key_agent__in=agents).order_by('-id')

    # Paginate the properties (e.g., 6 per page)
    # paginator = Paginator(properties, 6)
    # page_number = request.GET.get('page')
    # page_obj = paginator.get_page(page_number)

    context = {
        'user': user,
        'agency': agency,
        'agency_logo': agency.logo.url if agency.logo else None,
        'properties': properties,
    }
    return render(request, 'real_state/agency_agent/agencyproperties.html', context)



def agentpropadd(request):
    user_id = request.session.get('user_id')
    if not user_id:
        return redirect('login')

    user = get_object_or_404(sign_up, id=user_id)
    agent = get_object_or_404(Agent, user=user)

    if request.method == 'POST':
        form = PropertyForm(request.POST)
        image_form = MultipleImageUploadForm(request.POST, request.FILES)
        files = request.FILES.getlist('images')

        if form.is_valid():
            property_obj = form.save(commit=False)
            property_obj.key = user
            property_obj.key_agent = agent
            property_obj.save()

            for f in files:
                PropertyImage.objects.create(property=property_obj, image=f)

            return redirect('agent')
        else:
            print("Form errors:", form.errors)

    else:
        form = PropertyForm()
        image_form = MultipleImageUploadForm()

    context = {
        'form': form,
        'image_form': image_form,
        'user': user,
        'agent': agent,
        'agency_name': agent.agency.Agency_name,
        'agency_logo': agent.agency.logo.url if agent.agency.logo else None,
        'agent_profile_picture': agent.profile_picture.url if agent.profile_picture else None,
    }

    return render(request, 'real_state/agency_agent/addproper.html', context)

def agentlist(request):
    user_id = request.session.get('user_id')
    if not user_id:
        return redirect('login')
    user = get_object_or_404(sign_up, id=user_id)
    agency = get_object_or_404(Agency, user=user)
    agents = Agent.objects.filter(agency=agency)

    context = {
        'user': user,
        'agency': agency,
        'agency_logo': agency.logo.url if agency.logo else None,
        'agents': agents,
    }
    return render(request, 'real_state/agency_agent/agentlist.html', context)



def complete_agency_form(request):
    user_id = request.session.get('user_id')
    if not user_id:
        return redirect('login')
    user = get_object_or_404(sign_up, id=user_id)

    if user.role != 'agency':
        return redirect('login')
    # Prevent re-submission if already completed
    if Agency.objects.filter(user=user).exists():
        return redirect('agency')  # Redirect if already submitted

    if request.method == 'POST':
        form = AgencyForm(request.POST, request.FILES)
        if form.is_valid():
            agency = form.save(commit=False)
            agency.user = user
            agency.save()
            return redirect('agency')  # Redirect after successful submission
    else:
        form = AgencyForm()

    return render(request, 'real_state/agency_agent/agencyform.html', {'form': form})

def complete_agent_form(request):
    # Check if the user is logged in
    user_id = request.session.get('user_id')
    if not user_id:
        return redirect('login')  # Not logged in

    # Get the user object
    user = get_object_or_404(sign_up, id=user_id)

    # Step 3: Check if role is agent
    # if user.role != 'agent':
    #     return redirect('login')  # Prevent agencies or others

    # If already submitted form, redirect to dashboard
    if Agent.objects.filter(user=user).exists():
        return redirect('agent')

    # Show or process the form
    if request.method == 'POST':
        form = AgentForm(request.POST, request.FILES)
        if form.is_valid():
            agent = form.save(commit=False)
            agent.user = user
            agent.agency = form.cleaned_data['agency']
            agent.save()
            return redirect('agent')
    else:
        form = AgentForm()

    agencies = Agency.objects.values_list('Agency_name', flat=True)
    return render(request, 'real_state/agency_agent/agentform.html', {'form': form, 'agencies': agencies})
