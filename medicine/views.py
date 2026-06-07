from django.shortcuts import render
from django.contrib.auth.decorators import login_required

from .models import Medicine


@login_required
def medicine_list(request):

    medicines = Medicine.objects.all()

    return render(
        request,
        "medicines/medicine_list.html",
        {
            "medicines": medicines
        }
    )