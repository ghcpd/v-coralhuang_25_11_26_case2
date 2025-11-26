import os
from celery import Celery

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'demo_project.settings')
app = Celery('demo_project', broker='memory://', backend='rpc://')
app.conf.task_always_eager = True
app.conf.task_eager_propagates = True

app.autodiscover_tasks()
