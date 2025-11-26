from django.http import JsonResponse
from .tasks import square_numbers
from data.processor import summarize_table


def ping(request):
    return JsonResponse({'ok': True, 'message': 'pong'})


def process_example(request):
    # small data-processing path using a protected summarize_table helper
    data = {'a': [1, 2, 3], 'b': [4, 5, 6]}
    stats = summarize_table(data)

    # call a background-like task. For tests we call the task directly
    # to avoid backend/runtime issues with celery in constrained test
    # environments.
    task_result = square_numbers([1, 2, 3])

    return JsonResponse({'stats': stats, 'task_result': task_result})
