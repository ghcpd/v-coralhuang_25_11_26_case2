from demo_project.celery_app import app


@app.task
def square_numbers(arr):
    return [x * x for x in arr]
