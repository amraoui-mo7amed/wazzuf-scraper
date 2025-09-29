from requests_html import HTMLSession
import json
import os
import csv
from decouple import config

class Scraper:
    def __init__(self):
        self.base_url = "https://wuzzuf.net/search/jobs/?q="
        self.max_results = 15  # default per page

    def getSoup(self, url, search_term="python", page=0):
        if search_term:
            target_url = f"{url}{search_term.replace(' ', '+')}&start={page}"
        else:
            target_url = f"{url}&start={page}"

        session = HTMLSession()
        response = session.get(target_url)

        # render JavaScript (timeout can be increased if needed)
        response.html.render(timeout=20, sleep=2)

        print(f"Loaded: {target_url}")
        return response.html

    def getJobs(self, html, page_index=0):
        jobs = []
        index = page_index * self.max_results
        try:
            job_cards = html.find("div.css-ghe2tq.e1v1l3u10")
            if job_cards:
                print(f"[Page {page_index}] Found {len(job_cards)} job cards.")
                for idx, card in enumerate(job_cards, 1):
                    index += 1
                    job_title = card.find("a.css-o171kl", first=True)
                    job_location = card.find("span.css-16x61xq", first=True)
                    elapsed_time = card.find("div.css-eg55jf", first=True)
                    job_tags_box = card.find("div.css-5jhz9n", first=True)

                    job_tags = [tag.text.strip() for tag in job_tags_box.find("a")] if job_tags_box else []

                    if job_title:
                        job = {
                            "page_index": f"{page_index}",
                            "job_index": f"{index}",
                            "job_title": job_title.text.strip(),
                            "job_link": job_title.attrs.get("href"),
                            "job_location": job_location.text.strip() if job_location else None,
                            "elapsed_time": elapsed_time.text.strip() if elapsed_time else None,
                            "job_tags": job_tags
                        }
                        jobs.append(job)
        except Exception as e:
            print(f"Error extracting jobs: {e}")

        return jobs

    def save_to_json(self, data, filename="categories.json"):
        """Save data to a JSON file inside data/json folder."""
        try:
            folder = os.path.join("data", "json")
            os.makedirs(folder, exist_ok=True)

            filepath = os.path.join(folder, filename)
            with open(filepath, "w", encoding="utf-8") as f:
                json.dump(data, f, ensure_ascii=False, indent=4)
            print(f"Data saved to {filepath}")
        except Exception as e:
            print(f"Error saving to JSON: {e}")

    def save_to_csv(self, data, filename="categories.csv"):
        """Save list of dicts to a CSV file inside data/csv folder."""
        try:
            folder = os.path.join("data", "csv")
            os.makedirs(folder, exist_ok=True)

            filepath = os.path.join(folder, filename)

            if not data:
                print("No data to save.")
                return

            headers = data[0].keys()

            with open(filepath, "w", encoding="utf-8", newline="") as f:
                writer = csv.DictWriter(f, fieldnames=headers)
                writer.writeheader()
                writer.writerows(data)

            print(f"Data saved to {filepath}")
        except Exception as e:
            print(f"Error saving to CSV: {e}")

    def scrape_all_pages(self, search_term="python", max_results=15):
        """Loop through pages until reaching max_results."""
        all_jobs = []
        page = 0

        while len(all_jobs) < max_results:
            soup = self.getSoup(self.base_url, search_term, page)
            jobs = self.getJobs(soup, page_index=page)

            if not jobs:
                print("No more jobs found, stopping.")
                break

            all_jobs.extend(jobs)

            if len(all_jobs) >= max_results:
                break

            page += 1

        return all_jobs[:max_results]


if __name__ == "__main__":
    scraper = Scraper()
    search_terms = config("SEARCH_TERMS", "python").split(",")
    max_results = config("MAX_RESULTS", 15, cast=int)

    for term in search_terms:
        jobs = scraper.scrape_all_pages(term, max_results=max_results)
        scraper.save_to_json(jobs, f"jobs_{term}.json")
        print('---'*20)