import requests
from bs4 import BeautifulSoup
from pprint import pprint
import time
import threading



def download_and_save(url,log_file):
    logfile_url = f'{url}{log_file}'
    response = requests.get(logfile_url)
    with open(f"chapitre_07/{log_file}",'w') as f:
        f.write(response.text)
    
    
def main():
    start = time.perf_counter()
    url="https://logs.eolem.com/"
    response = requests.get(url)
    soup = BeautifulSoup(response.text,"html.parser") 
    # all_a = soup.find_all('a')
    # for a in all_a:
    #     if a['href'].endswith('.log'):
    #         print(a['href'])
    
    all_threads=[]
    all_a = [a['href'] for a in soup.find_all('a') if a['href'].endswith('.log') ]
    for ahref in all_a:
        th =threading.Thread(target=download_and_save,args=(url,ahref))
        th.start()        
        all_threads.append(th)
    
    
    
    for th in all_threads:
        th.join()   
    
    # [th.join() for th in all_threads]
    
      
        
    end = time.perf_counter()
    print(f"{end-start:.3}s")
if __name__=='__main__':
    main()
