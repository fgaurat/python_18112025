import requests
from bs4 import BeautifulSoup
from pprint import pprint
import time
import asyncio
import httpx



# async def download_and_save(url,log_file):
#     logfile_url = f'{url}{log_file}'
#     response = await requests.get(logfile_url)
#     with open(f"chapitre_07/{log_file}",'w') as f:
#         f.write(response.text)

async def async_requests_download_and_save(url,log_file):
    loop = asyncio.get_event_loop()
    
    logfile_url = f'{url}{log_file}'
    # response = await requests.get(logfile_url)
    response = await loop.run_in_executor(None, requests.get, logfile_url)

    with open(f"chapitre_07/{log_file}",'w') as f:
        f.write(response.text)

    
async def async_httpx_download_and_save(url,log_file,client):
    logfile_url = f'{url}{log_file}'
    
    response = await client.get(logfile_url)
    
    with open(f"chapitre_07/{log_file}",'w') as f:
        f.write(response.text)

async def main_requests():
    start = time.perf_counter()
    url="https://logs.eolem.com/"
    response = requests.get(url)
    soup = BeautifulSoup(response.text,"html.parser") 
    
    all_a = [a['href'] for a in soup.find_all('a') if a['href'].endswith('.log') ]
    all_coroutines = []
    for ahref in all_a:
        cr = async_requests_download_and_save(url,ahref)
        all_coroutines.append(cr)
    
    await asyncio.gather(*all_coroutines)
        
    end = time.perf_counter()
    print(f"{end-start:.3}s")

async def main():
    start = time.perf_counter()
    url="https://logs.eolem.com/"
    response = requests.get(url)
    soup = BeautifulSoup(response.text,"html.parser") 
    
    all_a = [a['href'] for a in soup.find_all('a') if a['href'].endswith('.log') ]
    all_coroutines = []
    async with httpx.AsyncClient() as client:
        for ahref in all_a:
            cr = async_httpx_download_and_save(url,ahref,client)
            all_coroutines.append(cr)
    
        await asyncio.gather(*all_coroutines)
        
    end = time.perf_counter()
    print(f"{end-start:.3}s")
if __name__=='__main__':
    asyncio.run(main())
