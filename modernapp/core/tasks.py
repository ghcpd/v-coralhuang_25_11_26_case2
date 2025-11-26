from celery import shared_task
from .data_processing import compute_stats


@shared_task
def compute_summary_stats(values):
    return compute_stats(values)
