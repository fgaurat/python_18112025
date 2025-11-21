import httpx
import asyncio
import time
from bs4 import BeautifulSoup



async def download(queue_download:asyncio.Queue,queue_save:asyncio.Queue,client):
    while True:
        url,log_file = await queue_download.get()
        logfile_url = f'{url}{log_file}'
        response = await client.get(logfile_url)
        p = log_file,response.text
        queue_save.put_nowait(p)
        queue_download.task_done()
        

async def save(queue_save:asyncio.Queue):
    while True:
        log_file,content = await queue_save.get()
        with open(f"chapitre_07/{log_file}",'w') as f:
            f.write(content)
        queue_save.task_done()

async def main():
    start = time.perf_counter()
    url="https://logs.eolem.com/"
    
    queue_download = asyncio.Queue()
    queue_save = asyncio.Queue()
    
    nb_download_workers = 10
    nb_save_workers = 5
    
    response = httpx.get(url)
    soup = BeautifulSoup(response.text,"html.parser") 
    all_a = [a['href'] for a in soup.find_all('a') if a['href'].endswith('.log') ]

    async with httpx.AsyncClient() as client:
        tasks=[]
        for i in range(nb_download_workers):
            t = asyncio.create_task(download(queue_download,queue_save,client))
            tasks.append(t)

        for i in range(nb_save_workers):
            t = asyncio.create_task(save(queue_save))
            tasks.append(t)

        for a in all_a:
            p = url,a
            queue_download.put_nowait(p)
            
        await queue_download.join()
        await queue_save.join()

        # [t.cancel() for t in tasks]
        for t in tasks:
            t.cancel()
        
    end = time.perf_counter()
    print(f"{end-start:.3}s")

if __name__=='__main__':
    asyncio.run(main())
