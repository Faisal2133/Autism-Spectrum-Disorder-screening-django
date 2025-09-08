# from django.http import HttpResponse
# from django.template import loader

# def members(request):
#   template = loader.get_template('myfirst.html')
#   return HttpResponse(template.render())

from django.shortcuts import render, redirect
from django.http import JsonResponse
from .utils.model_predictor import asd_predictor

def asd_screening_form(request):
    """Render the ASD screening form"""
    return render(request, 'members/asd_form.html')

def predict_asd(request):
    """Handle form submission and make prediction"""
    if request.method == 'POST':
        try:
            # Get form data
            form_data = {
                'A1_Score': int(request.POST.get('A1_Score', 0)),
                'A2_Score': int(request.POST.get('A2_Score', 0)),
                'A3_Score': int(request.POST.get('A3_Score', 0)),
                'A4_Score': int(request.POST.get('A4_Score', 0)),
                'A5_Score': int(request.POST.get('A5_Score', 0)),
                'A6_Score': int(request.POST.get('A6_Score', 0)),
                'A7_Score': int(request.POST.get('A7_Score', 0)),
                'A8_Score': int(request.POST.get('A8_Score', 0)),
                'A9_Score': int(request.POST.get('A9_Score', 0)),
                'A10_Score': int(request.POST.get('A10_Score', 0)),
                'age': int(request.POST.get('age', 0)),
                'gender': int(request.POST.get('gender', 0)),
                'jundice': int(request.POST.get('jundice', 0)),
                'austim': int(request.POST.get('austim', 0)),
                'result': int(request.POST.get('result', 0)),
                'used_app_before': int(request.POST.get('used_app_before', 0))
            }
            
            # Make prediction
            result = asd_predictor.predict(form_data)
            
            if 'error' in result:
                return render(request, 'members/asd_form.html', {
                    'error': result['error']
                })
            
            # Pass results to template
            return render(request, 'members/asd_result.html', {
                'result': result,
                'form_data': form_data
            })
            
        except Exception as e:
            return render(request, 'members/asd_form.html', {
                'error': f'Invalid input: {str(e)}'
            })
    
    return redirect('asd_screening_form')