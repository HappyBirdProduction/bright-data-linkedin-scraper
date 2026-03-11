import requests
import json
import urllib.parse
import sys

# ==========================================
# CONFIGURATION
# ==========================================
# Insert your Bright Data Web Unlocker API Key below
API_KEY = "PLEASE_INSERT_YOUR_BRIGHTDATA_API_KEY_HERE"
# Name of your specific unlocking zone configured in Bright Data
ZONE = "linkedin_search" 

def fetch_json_data(query: str, num_results: int = 15):
    """
    Given a search query (e.g. LinkedIn profiles), returns parsed Google SERP data.
    Note: Requires Bright Data's Web Unlocker setup as a JSON parsing endpoint.
    """
    if API_KEY == "PLEASE_INSERT_YOUR_BRIGHTDATA_API_KEY_HERE":
        print("ERROR: Please configure your API_KEY in the script first.")
        sys.exit(1)

    headers = {
        'Authorization': f'Bearer {API_KEY}',
        'Content-Type': 'application/json'
    }
    
    # We query google search through Bright Data proxy
    url = f'https://www.google.com/search?q={urllib.parse.quote(query)}&num={num_results}'
    
    data = {
        'zone': ZONE,
        'url': url,
        'format': 'json' # Assuming the zone returns parsed JSON
    }
    
    try:
        response = requests.post('https://api.brightdata.com/request', json=data, headers=headers)
        if response.status_code == 200:
            json_data = response.json()
            # If the response contains parsed 'organic' results (SERP API logic):
            if 'organic' in json_data:
                for item in json_data['organic']:
                    print(f"- [LINK]: {item.get('link')} | [TITLE]: {item.get('title')}")
            else:
                print("Raw organic parsing was not found. Please review the output keys:", json_data.keys())
        else:
             print("API ERROR:", response.status_code, response.text[:200])
             
    except Exception as e:
        print("EXCEPTION OCCURRED:", e)

if __name__ == "__main__":
    # Example usage: Find AI Recruiters in Dubai
    test_query = 'site:ae.linkedin.com/in/ intitle:"talent" OR intitle:"recruiter" "AI" Dubai'
    fetch_json_data(test_query)