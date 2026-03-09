from django.shortcuts import render

def index(request):
    result = None
    error = None
    if request.method == 'POST':
        try:
            num1 = float(request.POST.get('num1'))
            num2 = float(request.POST.get('num2'))
            operation = request.POST.get('operation')

            if operation == 'add':
                result = num1 + num2
            elif operation == 'subtract':
                result = num1 - num2
            elif operation == 'multiply':
                result = num1 * num2
            elif operation == 'divide':
                if num2 != 0:
                    result = num1 / num2
                else:
                    error = "Division by zero is not allowed."
            
            # Format result to remove .0 if it's an integer
            if result is not None and result.is_integer():
                result = int(result)
        except (ValueError, TypeError):
            error = "Please enter valid numeric values."

    return render(request, 'calc/index.html', {'result': result, 'error': error})
