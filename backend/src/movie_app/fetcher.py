from bs4 import BeautifulSoup
from time import sleep
from random import uniform
import requests
from fake_useragent import UserAgent
from tenacity import retry, retry_if_exception, stop_after_attempt, wait_exponential

class BlockedError(Exception):
    pass

class Fetcher:
    def __init__(self, delay: float = 0):
        self.ua = UserAgent()
        self.session = requests.Session()
        self.session.headers.update({'User-Agent': self.ua.random})
        self.delay = delay

    def is_retryable_exception(exception: Exception) -> bool:
        if isinstance(exception, (requests.exceptions.Timeout, requests.exceptions.ConnectionError)):
            return True

        if not isinstance(exception, requests.exceptions.HTTPError):
            return False
        
        response = getattr(exception, "response", None)
        if response is None or not hasattr(response, "status_code"):
            return False
        
        return response.status_code in [429, 500, 502, 503, 504]

    @retry(
        stop=stop_after_attempt(5),
        wait=wait_exponential(multiplier=1, min=4, max=30),
        retry=retry_if_exception(is_retryable_exception)
    )
    def fetch_page(self, url: str, delay: float) -> bytes:

        if delay <= 2.99:
            sleep_duration = round(uniform(1, 3), 2)
        else:
            sleep_duration = round(uniform(delay - (delay / 2), delay), 2)
        
        sleep(sleep_duration)

        try:
            response = self.session.get(url, timeout=10)
            if response.status_code == 403 or response.headers.get("cf-mitigated"):
                raise BlockedError(f"Blocked by Cloudflare at {url}")
            response.raise_for_status()
            return response.content
        except requests.exceptions.RequestException as e:
            print(e)
            raise

    def make_soup(self, html: bytes) -> BeautifulSoup:
        return BeautifulSoup(html, "html.parser")
    
    def fetch_soup(self, url: str, delay: float | None = None) -> BeautifulSoup:
        content = self.fetch_page(url, self.delay if delay is None else delay)
        return self.make_soup(content)
    
fetcher = Fetcher()