from django.contrib.auth.decorators import login_required
from django.shortcuts import render, redirect
from .forms import CalculatorForm
from .models import Calculation

@login_required
def calculator_view(request):
    calculations = Calculation.objects.filter(user=request.user)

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
            else:
                result = num1 / num2 if num2 != 0 else 0

            Calculation.objects.create(
                user=request.user,
                num1=num1,
                num2=num2,
                operator=operator,
                result=result
            )

            return redirect('/')
    else:
        form = CalculatorForm()

    return render(request, 'calculator/calculator.html', {
        'form': form,
        'calculations': calculations
    })
