from django.shortcuts import render, redirect
from django.contrib import messages
from django.db.models import Count, Prefetch
from tasks.models import Company
from tasks.forms import ForceModelForm, PresentModelForm, PermanentModelForm

# ---------------------------------------------------
# Dashboard
# ---------------------------------------------------
def Dashboard(request):
    return render(request, 'dashboard/dashboard.html')

# ---------------------------------------------------
# Force Bio Data Entry 
# ---------------------------------------------------
def Force_bio(request):
    # Default blank forms (GET request) 
    force_form = ForceModelForm()
    present_form = PresentModelForm()
    permanent_form = PermanentModelForm()

    # POST REQUEST
    if request.method == 'POST':
        force_form = ForceModelForm(request.POST)
        present_form = PresentModelForm(request.POST)
        permanent_form = PermanentModelForm(request.POST)
        
        if force_form.is_valid() and present_form.is_valid() and permanent_form.is_valid():
            # Save main member
            force = force_form.save(commit=False)
            force.coy = force 
            force.save()
            # Save Present Address
            present = present_form.save(commit=False)
            present.member = force 
            present.save()
            # Save Permanent Address
            permanent = permanent_form.save(commit=False)
            permanent.member = force 
            permanent.save() 
            
            messages.success(request, "Data Save Successfully") 
            
            return redirect('force_bio') 
    
    context = {
        'force_form': force_form,
        'present_form': present_form, 
        'permanent_form': permanent_form, 
    } 
    return render(request, 'dashboard/bio.html', context)

# ---------------------------------------------------
# Delete Member (AJAX)
# ---------------------------------------------------


# ---------------------------------------------------
# Company Stats
# ---------------------------------------------------
