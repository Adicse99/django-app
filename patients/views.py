from django.shortcuts import render, get_object_or_404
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

def patient_detail(request, pk):

    patient = get_object_or_404(
        patients,
        pk=pk
    )

    return render(
        request,
        'patients/patient_detail.html',
        {
            'patient': patient
        }
    )