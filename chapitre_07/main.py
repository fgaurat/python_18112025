import requests
from bs4 import BeautifulSoup
from pprint import pprint
import time

def main():
    start = time.perf_counter()
    url="https://logs.eolem.com/"
    response = requests.get(url)
    soup = BeautifulSoup(response.text,"html.parser") 
    # all_a = soup.find_all('a')
    # for a in all_a:
    #     if a['href'].endswith('.log'):
    #         print(a['href'])
    
    all_a = [a['href'] for a in soup.find_all('a') if a['href'].endswith('.log') ]
    for ahref in all_a:
        logfile_url = f'{url}{ahref}'
        response = requests.get(logfile_url)
        with open(f"chapitre_07/{ahref}",'w') as f:
            f.write(response.text)
    
    end = time.perf_counter()
    print(f"{end-start:.3}s")
if __name__=='__main__':
    main()
