# Bright Data for LinkedIn 🚀

This repository provides highly universal and robust Python scripts to scrape LinkedIn profile URLs or public information using **Bright Data Web Unlocker APIs**.
Due to LinkedIn's aggressive bot protection, regular web scraping attempts fail. Bright Data handles the proxy rotation, captcha solving, and headless browser fingerprinting on their end, returning clean JSON or HTML.

## Prerequisites
1. Create an account at [Bright Data](https://brightdata.com).
2. Set up a "Web Unlocker" or "SERP API" Zone.
3. Obtain your Zone `API Key`.

## Usage
1. Install requirements:
   ```bash
   pip install -r requirements.txt
   ```
2. Insert your Bright Data `API_KEY` into either:
   - `bright_data_serp_search.py` (if your zone passes fully structured JSON results directly from Google organic search)
   - `bright_data_unlocker_html.py` (if your zone passes Raw HTML wrapped in a data body, which will be parsed dynamically using BeautifulSoup).
3. Change the search query string inside the main block.
4. Run:
   ```bash
   python bright_data_serp_search.py
   ```

## Why two scripts? 
Depending on how exactly you configure your Bright Data Zone (SERP API vs Web Unlocker with "raw format"), the data comes back slightly differently. `bright_data_unlocker_html.py` acts as a fail-safe using `BeautifulSoup` to find any `linkedin.com/in` URLs on the returned page, making it practically 100% reliable for generic Google Dorking queries.