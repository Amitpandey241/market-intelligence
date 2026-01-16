
# from selenium.webdriver.common.by import By
# from selenium.webdriver.common.keys import Keys
# from time import sleep
# from datetime import datetime

# from .selenium_utils import get_driver
# from app.utils.config import TWITTER_USERNAME, TWITTER_PASSWORD


import time
import requests
from bs4 import BeautifulSoup
# from datetime import datetime, timezone
from app.utils.logger import logger



class TwitterScraper:
    NITTER_MIRRORS = [
    "https://nitter.poast.org/search",
    "https://nitter.net/search",
    "https://nitter.it/search",
    "https://nitter.lacontrevoie.fr/search",
    "https://nitter.unixfox.eu/search",
    ]


    HEADERS = {
        "User-Agent": (
            "Mozilla/5.0 (X11; Linux x86_64) "
            "AppleWebKit/537.36 (KHTML, like Gecko) "
            "Chrome/120.0 Safari/537.36"
        ),
        "Accept-Language": "en-US,en;q=0.9",
    }

    def scrape_hashtag(self, hashtag, limit):
        tweets = []
        seen = set()

        for base_url in self.NITTER_MIRRORS:
            try:
                params = {"q": hashtag, "f": "tweets"}

                while len(tweets) < limit:
                    resp = requests.get(
                        base_url,
                        params=params,
                        headers=self.HEADERS,
                        timeout=15
                    )

                    soup = BeautifulSoup(resp.text, "html.parser")
                    items = soup.select("div.timeline-item")

                    if not items:
                        break

                    for item in items:
                        content = item.select_one("div.tweet-content")
                        if not content:
                            continue

                        text = content.get_text(" ", strip=True)
                        if not text or text in seen:
                            continue

                        seen.add(text)
                        tweets.append({
                            "hashtag": hashtag,
                            "content": text
                        })

                        if len(tweets) >= limit:
                            break

                    more = soup.select_one("div.show-more a")
                    if more and "cursor=" in more["href"]:
                        params["cursor"] = more["href"].split("cursor=")[-1]
                        time.sleep(1)
                    else:
                        break

                if tweets:
                    return tweets  

            except requests.exceptions.RequestException as e:
                logger.warning(f" Mirror failed {base_url} : {e}")
                continue  

        return []
