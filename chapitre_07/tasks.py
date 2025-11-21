from celery import Celery
import requests

app = Celery('tasks', broker='pyamqp://guest@localhost//',backend="rpc://")

@app.task
def add(x, y):
    return x + y

@app.task
def download(args):
    url,log_file = args
    response = requests.get(f"{url}{log_file}")
    return log_file,response.text


@app.task
def save(args):
    log_file,log_content = args
    with open(log_file,"w") as f:
        f.write(log_content)