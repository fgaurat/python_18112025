from celery import Celery,group,signature,chain
import time
import requests
from bs4 import BeautifulSoup


def main():
    app = Celery('tasks', broker='pyamqp://guest@localhost//',backend="rpc://")
    result = app.send_task('tasks.add',args=[2,3])
    print(result.get())
    start = time.perf_counter()
    url="https://logs.eolem.com/"

    response = requests.get(url)
    soup = BeautifulSoup(response.text,"html.parser") 
    all_a = [a['href'] for a in soup.find_all('a') if a['href'].endswith('.log') ]

    # # Download group
    # download_tasks = [signature("tasks.download",args=[(url,log_file)]) for log_file in all_a]
    # download_group = group(download_tasks)
    # result_download = download_group()
    
    # # Save group
    # save_tasks = [signature("tasks.save",args=[to_save]) for to_save in result_download.get()]
    # save_group = group(save_tasks)
    # result_save = save_group()

    for log_file in all_a:
        the_chain = chain(
            signature("tasks.download",args=[(url,log_file)]),
            signature("tasks.save")
        )
        
        the_chain()
    
    
    end = time.perf_counter()
    print(f"{end-start:.3}s")
    
        
if __name__=='__main__':
    main()
