from django.shortcuts import render, redirect
from .forms import CalculatorForm
from .models import Calculation

def calculator_view(request):
    form = CalculatorForm()
    result = None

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

            Calculation.objects.create(
                num1=num1,
                num2=num2,
                operator=operator,
                result=result
            )

            return redirect('calculator')

    calculations = Calculation.objects.all().order_by('-created_at')

    return render(request, 'calculator/calculator.html', {
        'form': form,
        'result': result,
        'calculations': calculations
    })
