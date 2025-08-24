import requests
from bs4 import BeautifulSoup
import json
import csv
from datetime import datetime
from urllib.parse import urljoin
import os


BBC_URL = 'https://www.bbc.com/'
REUTERS_URL = "https://www.reuters.com/"

URL_list = [BBC_URL , REUTERS_URL]

session = requests.session()
session.headers.update({
     "accept-encoding":"gzip, deflate, br, zstd",
     "accept-language":"en-US,en;q=0.9",
     "user-agent":"Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/139.0.0.0 Safari/537.36"
    })

def fetch(url):
    resp = session.get(url)
    resp.raise_for_status()
    return BeautifulSoup(resp.text , "html.parser")


def extractBBCArticles(soup ,url, maxItems=10):
    seen = set()
    result = []
    script_tag = soup.find("script" , {"id": "__NEXT_DATA__"})
    json_text = script_tag.text
    data = json.loads(json_text)

    sections = data["props"]["pageProps"]["page"]["@\"home\","]["sections"]
    for section in sections:
        if not "content" in section:
            continue
        for contents in section["content"]:
            if (len(result) == maxItems):
                return result
            else:
                    Headline = contents.get("title" , "")
                    href = contents.get("href" ,None)
                    Headline_URL = urljoin(url , href)  if href else None
                    if "metadata" in contents:
                        Publication_Date = contents["metadata"].get("firstUpdated" , None)
                        if Publication_Date:
                            Publication_Date = datetime.fromtimestamp(Publication_Date/1000).replace(microsecond=0)

                        if Headline_URL and Headline_URL not in seen:
                            seen.add(Headline_URL)
                            result.append({
                                "Headline" : Headline,
                                "URL": Headline_URL,
                                "Publication Date": Publication_Date
                            })
    return result



def extractReutersArticles(soup ,url, maxItems=10):
    seen = set()
    result = []
    main_tag = soup.find("main", {"id": "main-content"})
    if not main_tag:
        return result
    
    for sections in main_tag.find_all("section"):
        ul = sections.find("ul")
        if not ul:
            continue
        
        for lis in ul.find_all("li"):
            if (len(result) == maxItems):
                return result
            
            title_block = lis.find("div" , {"data-testid": "Title"})
            if not title_block:
                continue

            #Headline
            title_span = title_block.find("span")
            Headline = title_span.text.strip() if title_span else None

            #url
            linktag = title_block.find("a")
            Headline_URL = urljoin(url , linktag["href"]) if linktag else None

            #date
            timestamp_tag = lis.find("time")
            timestamp = timestamp_tag.get("datetime") if timestamp_tag else None
            if timestamp:
                #converting ISO to datetime obje
                date_obj = datetime.fromisoformat(timestamp.replace("Z" ,"+00:00"))
                #Convert to local time and strip tzinfo
                date_obj = date_obj.astimezone().replace(tzinfo=None)
                #Format to desired style
                Publication_Date = date_obj.strftime("%Y-%m-%d %H:%M:%S")
            else: 
                Publication_Date = None
                
            if Headline_URL and Headline_URL not in seen:
                seen.add(Headline_URL)
                result.append({
                    "Headline" : Headline,
                    "URL": Headline_URL,
                    "Publication Date": Publication_Date
                })

    return result



def saveToCsv(fileName , data):
    file_exists = os.path.exists(fileName)
    with open(fileName , "a" , newline="" , encoding="utf-8") as file:
        writer = csv.DictWriter(file , fieldnames=["Headline", "URL", "Publication Date"])
        if not file_exists:
            writer.writeheader()
            writer.writerows(data)
        else:
            writer.writerows(data)


if __name__ == "__main__":
    for url in URL_list:
        if "bbc" in url:
            soup = fetch(url)
            data = extractBBCArticles(soup ,url, 20)
            saveToCsv("NewsHeadlines.csv" , data)
        if "reuters" in url:
            soup = fetch(url)
            data = extractReutersArticles(soup ,url, 20)
            saveToCsv("NewsHeadlines.csv" , data)





