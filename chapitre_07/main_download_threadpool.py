import requests
from bs4 import BeautifulSoup
from pprint import pprint
import time
import concurrent.futures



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

    
    all_threads=[]
    all_a = [a['href'] for a in soup.find_all('a') if a['href'].endswith('.log') ]


    with concurrent.futures.ThreadPoolExecutor(max_workers=10) as executor:
        executor.map(download_and_save,[url]*len(all_a),all_a)
      
        
    end = time.perf_counter()
    print(f"{end-start:.3}s")
if __name__=='__main__':
    main()
