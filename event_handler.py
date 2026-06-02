from multiprocessing import context

from django.shortcuts import redirect, render
from django.http import HttpResponse
from django.urls import reverse
from .models import Doctor
    #method to update doctor details
from django.shortcuts import render, get_object_or_404
from django.http import HttpResponse


def login(request):
    return render(request, 'login.html')


def signup(request):
    return render(request, 'signup.html')


def password(request):
    return render(request, 'forgotpassword.html')


def dashboard(request):
    return render(request, 'dashboard.html')


def doctor(request):
    return render(request, 'doctor.html')

# fetching active doctors
def activedoctors(request):
    getactivedoctors = Doctor.objects.all()

    context = {
        "getactivedoctors": getactivedoctors
    }

    return render(request, 'activedoctors.html', context)

#fetching active doctors
def inactivedoctors(request):
    getinactivedoctors = Doctor.objects.all()
    context = {
        "getactivedoctors": getinactivedoctors
    }

    return render(request, 'inactivedoctors.html', context)


def patient(request):
    return render(request, 'patient.html')


def stuff(request):
    return render(request, 'stuff.html')


def system_users(request):
    return render(request, 'system_users.html')


def report(request):
    return render(request, 'report.html')


def assign_consultant(request):
    return render(request, 'assign_consultant.html')


def lab(request):
    return render(request, 'lab.html')


def scan(request):
    return render(request, 'scan.html')


def save_doctor(request):

    if request.method == "POST":

        firstname = request.POST.get("firstname")
        lastname = request.POST.get("lastname")
        gender = request.POST.get("gender")
        email = request.POST.get("email")
        specialization = request.POST.get("specialization")
        department = request.POST.get("department")
        phone = request.POST.get("phone")
        status = request.POST.get("status")

        # validate fields
        if (firstname == "" or lastname == "" or gender is None or email == "" or specialization == "" or department is None or phone == "" or status=="None"):    
            
            
            #find the activate doctors url and redirect to it
            activedoctorsurl = reverse(activedoctors)

            alert = """
                        <script>
                            alert('Oops! All fields are required');
                            window.history.back();
                        </script>
                        """

            return HttpResponse(alert)
        
        else:
            # create doctor object
            doctor = Doctor(firstname=firstname, lastname=lastname, gender=gender, email=email, specialization=specialization, department=department, phone=phone , status=status)

                # save to database
            doctor.save()

            activedoctorsurl = reverse(activedoctors)
            alert = f"""
                <script>
                alert('Doctor saved successfully.');
                window.location.href = "{ activedoctorsurl}";
                    </script>
                    """
                
            return HttpResponse(alert)
        
    return render(request, 'doctor.html')



def update_doctor(request, doctor_id):

    doctor = get_object_or_404(Doctor, id=doctor_id)

    if request.method == "POST":

        doctor.firstname = request.POST.get("firstname")
        doctor.lastname = request.POST.get("lastname")
        doctor.gender = request.POST.get("gender")
        doctor.email = request.POST.get("email")
        doctor.specialization = request.POST.get("specialization")
        doctor.department = request.POST.get("department")
        doctor.phone = request.POST.get("phone")
        doctor.status = request.POST.get("status")

        doctor.save()
        
                  

        return HttpResponse("""
                <script>
                    alert('Record updated successfully');
                    window.history.back();
                </script>
            """)

    context = {
            "Doctor": doctor
        }
 
    return render(request, 'editdoctor.html', context)



def delete_doctor(request, doctor_id):

    doctor = get_object_or_404(Doctor, id=doctor_id)

    if request.method == "POST":
        doctor.delete()

        return HttpResponse("""
            <script>
                alert('Doctor deleted successfully');
                window.location.href = '/dashboard';
            </script>
        """)

    context = {
        "Doctor": doctor
    }

    return render(request, 'delete.html', context)