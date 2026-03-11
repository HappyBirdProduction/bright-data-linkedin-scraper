# 🧠 AI Prompt Instructions

**Target Audience:** Any LLM / AI Assistant (e.g. ChatGPT, Claude, AntiGravity)  
**Goal:** Instruct the user how to configure Bright Data and run these scripts to extract LinkedIn profiles in bulk.

---

### 👉 Copy & Paste the prompt below to your AI Assistant:

```text
Act as an expert Python Developer and Data Engineer.
I want to use the scripts in this 'Bright_Data_for_LinkedIn' folder to scrape LinkedIn profiles because direct scraping is blocked.
Please guide me through setting this up.

Follow exactly these steps one by one, waiting for my confirmation after each:

1. Instruct me to go to brightdata.com, create an account, and set up a "Web Unlocker" or "SERP API" zone.
2. Ask me to provide you with my newly generated Zone API Key.
3. Once I provide the key, modify the `API_KEY` variable inside `bright_data_serp_search.py` and `bright_data_unlocker_html.py` on my local machine.
4. Ask me what specific roles or keywords I am looking for (e.g. "AI Recruiters in Dubai" or "Software Engineers in London").
5. Based on my response, craft a Google Dork query (e.g. `site:linkedin.com/in/ intitle:"Software Engineer" London`) and replace the `test_query` variable inside the script.
6. Install the requirements (`pip install -r requirements.txt`) and run the script. 
7. Output the discovered profile URLs to me or save them to a Markdown file.
```