import requests
import json
import urllib.parse
from bs4 import BeautifulSoup
import re
import sys

# ==========================================
# CONFIGURATION
# ==========================================
# Replace with your Bright Data API Key.
API_KEY = "PLEASE_INSERT_YOUR_BRIGHTDATA_API_KEY_HERE"
# Name of your specific zone in Bright Data (e.g. Web Unlocker)
ZONE = "linkedin_search"

def extract_linkedin_urls(html_content: str):
    """
    Parses Google SERP raw HTML to extract actual LinkedIn `in/` profile URLs. 
    It decodes tracking parameters and sanitizes URLs.
    """
    soup = BeautifulSoup(html_content, 'html.parser')
    unique_links = set()
    
    for a in soup.find_all('a'):
        link = a.get('href', '')
        if 'linkedin.com/in/' in link:
            # Clean Google redirect wrappers (url=...)
            clean_url = re.sub(r'&.*', '', link.split('url=')[-1]) if 'url=' in link else link
            clean_url = urllib.parse.unquote(clean_url)
            unique_links.add(clean_url)
            
    return list(unique_links)

def raw_search_google(query: str, num_results: int = 15):
    """
    Connects to Bright Data API to retrieve raw HTML from Google search.
    This bypasses captchas and geographic blocks relying on Bright Data proxies.
    """
    if API_KEY == "PLEASE_INSERT_YOUR_BRIGHTDATA_API_KEY_HERE":
        print("ERROR: Please configure your API_KEY in the script first.")
        sys.exit(1)

    headers = {
        'Authorization': f'Bearer {API_KEY}',
        'Content-Type': 'application/json'
    }
    
    # We ask Google Search. Using 'raw' format in Bright Data returns the exact HTML.
    url = f'https://www.google.com/search?q={urllib.parse.quote(query)}&num={num_results}'
    data = {
        'zone': ZONE,
        'url': url,
        'format': 'raw'
    }
    
    print(f"[*] Querying Bright Data for: '{query}'...")
    try:
        response = requests.post('https://api.brightdata.com/request', json=data, headers=headers)
        if response.status_code == 200:
            print("[*] Successfully retrieved response. Parsing HTML...")
            # If Bright Data wrapped it in a JSON body anyway:
            try:
                j = response.json()
                html_body = j.get('body', response.text)
            except json.JSONDecodeError:
                html_body = response.text
                
            linkedin_profiles = extract_linkedin_urls(html_body)
            
            print("\n--- FOUND PROFILES ---")
            for profile in linkedin_profiles:
                print(f"- {profile}")
            print(f"Total found: {len(linkedin_profiles)}\n")
            
        else:
            print(f"API ERROR (Status {response.status_code}):", response.text[:200])
             
    except Exception as e:
        print("EXCEPTION OCCURRED:", e)

if __name__ == "__main__":
    test_query = 'site:sa.linkedin.com/in/ intitle:"talent" OR intitle:"recruiter" "AI" Riyadh'
    raw_search_google(test_query)