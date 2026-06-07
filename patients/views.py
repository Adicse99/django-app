from django.shortcuts import render
from django.contrib.auth.decorators import login_required

from .models import patients


@login_required
def patient_list(request):

    patientss = patients.objects.all()

    context = {
        "patients": patientss
    }

    return render(
        request,
        "patients/patient_list.html",
        context
    )