from django.shortcuts import render, redirect, get_object_or_404
from .models import Staff


# Home page
def home(request):
    return render(request, 'staff/home.html')


# Add staff
def add_staff(request):

    if request.method == 'POST':

        name = request.POST['name']
        email = request.POST['email']
        phone = request.POST['phone']
        department = request.POST['department']
        designation = request.POST['designation']

        Staff.objects.create(
            name=name,
            email=email,
            phone=phone,
            department=department,
            designation=designation
        )

        return redirect('staff_list')

    return render(request, 'staff/add_staff.html')


# View staff
def staff_list(request):

    staff = Staff.objects.all()

    return render(request, 'staff/staff_list.html', {
        'staff': staff
    })


# Edit staff
def edit_staff(request, id):

    staff = get_object_or_404(Staff, id=id)

    if request.method == 'POST':

        staff.name = request.POST['name']
        staff.email = request.POST['email']
        staff.phone = request.POST['phone']
        staff.department = request.POST['department']
        staff.designation = request.POST['designation']

        staff.save()

        return redirect('staff_list')

    return render(request, 'staff/add_staff.html', {
        'staff': staff
    })


# Delete staff
def delete_staff(request, id):

    staff = get_object_or_404(Staff, id=id)

    if request.method == 'POST':
        staff.delete()

    return redirect('staff_list')