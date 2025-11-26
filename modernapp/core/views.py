import json
from django.conf import settings
from django.http import JsonResponse
from django.views.decorators.http import require_GET, require_POST
from django.views.decorators.csrf import csrf_exempt

from .data_processing import compute_stats
from .tasks import compute_summary_stats


@require_GET
def health(request):
    return JsonResponse({"status": "ok", "version": settings.VERSION})


@csrf_exempt
@require_POST
def stats_view(request):
    try:
        payload = json.loads(request.body.decode("utf-8"))
        values = payload.get("values", [])
        if not isinstance(values, list):
            raise ValueError("values must be a list")
        results = compute_stats(values)
        return JsonResponse({"status": "ok", "results": results})
    except Exception as exc:  # noqa: BLE001
        return JsonResponse({"status": "error", "error": str(exc)}, status=400)


@csrf_exempt
@require_POST
def stats_task_view(request):
    payload = json.loads(request.body.decode("utf-8"))
    values = payload.get("values", [])
    task_result = compute_summary_stats.delay(values)
    return JsonResponse({"status": "ok", "results": task_result.get()})
