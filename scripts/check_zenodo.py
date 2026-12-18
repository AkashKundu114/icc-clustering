import urllib.request
import re

url = 'https://doi.org/10.5281/zenodo.23891237'
req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64)'})
try:
    with urllib.request.urlopen(req, timeout=10) as resp:
        print('Status:', resp.status)
        print('URL:', resp.geturl())
        html = resp.read().decode('utf-8', errors='ignore')
        m_title = re.search(r'<title>(.*?)</title>', html)
        if m_title:
            print('Page Title:', m_title.group(1))
        # Look for github repo link, release tag, or version
        links = re.findall(r'href=[\"\'](https?://github\.com/[^\"\']+)[\"\']', html)
        print('GitHub links:', set(links))
        tags = re.findall(r'v\d+\.\d+\.\d+', html)
        print('Tags found:', set(tags))
except Exception as e:
    print('Error:', e)
