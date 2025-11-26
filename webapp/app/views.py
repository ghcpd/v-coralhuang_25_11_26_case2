from django.http import JsonResponse
from django.views.decorators.http import require_GET
import json
from data_processing import compute_values

def health_check(request):
    return JsonResponse({'status': 'ok'})

@require_GET
def compute(request):
    # basic compute endpoint to exercise numpy/pandas/scipy
    # parse numbers from query param 'nums', e.g., ?nums=1,2,3
    nums = request.GET.get('nums', '')
    try:
        numbers = [float(n) for n in nums.split(',') if n.strip()]
    except Exception:
        return JsonResponse({'error': 'invalid numbers'}, status=400)
    result = compute_values(numbers)
    return JsonResponse({'result': result})
