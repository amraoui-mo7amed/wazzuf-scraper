 # Wuzzuf Job Scraper  
  
 This project is a Python-based web scraper for Wuzzuf job listings.  
 It allows scraping multiple pages for a given search term and saves the results as JSON and CSV files.  
  
 ## Features  
 - Scrape job listings from Wuzzuf.net  
 - Supports multiple search terms  
 - Automatically loops through pages until reaching the specified maximum results  
 - Saves data in JSON and CSV formats  
 - Stores files in `data/json` and `data/csv` directories  
  
 ## Requirements  
 - Python 3.10+  
 - Packages listed in `requirements.txt`   
  
 ## Installation  
 1. Clone the repository:  
 ```bash  
 git clone https://github.com/amraoui-mo7amed/wazzuf-scraper
 cd wazzuf-scraper  
 ```  
 2. Create a virtual environment and activate it:  
 ```bash  
 python -m venv .venv  
 source .venv/bin/activate   # Linux/macOS  
 .venv\Scripts\activate      # Windows  
 ```  
 3. Install dependencies:  
 ```bash  
 pip install -r requirements.txt  
 ```  
 4. Create a `.env` file to configure search terms and max results:  
 ```env  
 SEARCH_TERMS=python,java,javascript  
 MAX_RESULTS=15  
 ```  
  
 ## Usage  
 Run the scraper:  
 ```bash  
 python main.py  
 ```  
 The script will:  
 - Scrape job listings for each search term  
 - Save JSON files in `data/json` (e.g., `jobs_python.json`)  
 - Print progress to the console  
  
 ## Folder Structure  
 ```  
 wazzuf-scraper/  
 ├── data/  
 │   ├── json/  
 │   └── csv/  
 ├── main.py  
 ├── requirements.txt  
 └── README.md  
 ```  
  
 ## Notes  
 - The scraper uses `requests-html` to render JavaScript on the Wuzzuf website.  
 - You can adjust `MAX_RESULTS` in the `.env` file to control how many jobs are scraped per search term.  
 - The scraper will stop if there are no more jobs found on subsequent pages.  
  
 ## Disclaimer  
 Scraping Wuzzuf's website is subject to their Terms of Service. Use this project responsibly.  
