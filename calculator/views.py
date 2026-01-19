from django.shortcuts import render
from django.contrib.auth.decorators import login_required
from django.utils.timezone import now
from .forms import CalculatorForm
from .models import Calculation

def calculator_view(request):
    form = CalculatorForm()
    calculations = []

    # LOGGED IN USER
    if request.user.is_authenticated:
        calculations = Calculation.objects.filter(
            user=request.user
        ).order_by('-created_at')

    # GUEST USER (SESSION)
    else:
        calculations = request.session.get('guest_calculations', [])

    # FORM SUBMIT
    if request.method == "POST":
        form = CalculatorForm(request.POST)
        if form.is_valid():
            num1 = form.cleaned_data['num1']
            num2 = form.cleaned_data['num2']
            operator = form.cleaned_data['operator']

            if operator == '+':
                result = num1 + num2
            elif operator == '-':
                result = num1 - num2
            elif operator == '*':
                result = num1 * num2
            elif operator == '/':
                result = num1 / num2 if num2 != 0 else 0

            # SAVE FOR LOGGED IN USER
            if request.user.is_authenticated:
                Calculation.objects.create(
                    user=request.user,
                    num1=num1,
                    num2=num2,
                    operator=operator,
                    result=result
                )

            # SAVE FOR GUEST (SESSION)
            else:
                guest_data = request.session.get('guest_calculations', [])

                guest_data.insert(0, {
                    'num1': num1,
                    'num2': num2,
                    'operator': operator,
                    'result': result,
                    'created_at': now().strftime("%d %b %Y %H:%M")
                })

                request.session['guest_calculations'] = guest_data
                request.session.modified = True

            return render(request, 'calculator/calculator.html', {
                'form': CalculatorForm(),
                'calculations': calculations
            })

    return render(request, 'calculator/calculator.html', {
        'form': form,
        'calculations': calculations
    })
