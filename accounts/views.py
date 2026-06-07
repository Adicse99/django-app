from django.shortcuts import render
from django.shortcuts import render
from django.shortcuts import redirect

from .forms import SignUpForm
# Create your views here.

def signup_view(request):

    if request.method == 'POST':

        form = SignUpForm(
            request.POST
        )

        if form.is_valid():

            form.save()

            return redirect(
                'login'
            )

    else:

        form = SignUpForm()

    return render(
        request,
        'accounts/signup.html',
        {
            'form': form
        }
    )