"""
Topic: scrape_pages | Concept: scraping | Stage: 05-integrations
Run:   .venv/bin/python 05-integrations/scraping/scrape_pages.py

Explore:
* Fetch HTML with requests, parse it with BeautifulSoup (CSS selectors via select())
* Follow the "next" link until there is none: pagination
* Be polite: identify yourself with a User-Agent, wait between requests,
  respect robots.txt (urllib.robotparser), and check the site's terms of use
* Prefer an official API or data export when one exists
* Save results as CSV; parse prices into numbers, not strings
* This lesson serves its own fake catalogue on 127.0.0.1, so it needs no internet
"""

import csv
import sys
import tempfile
import threading
import time
import urllib.robotparser
from decimal import Decimal
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.parse import urljoin

try:
    import requests
    from bs4 import BeautifulSoup
except ImportError:
    sys.exit("requests/beautifulsoup4 not installed: run .venv/bin/pip install -r 05-integrations/requirements.txt")

USER_AGENT = "learning-scraper/1.0 (+https://example.com/contact)"
DELAY_SECONDS = 0.1

PRODUCTS = [
    ("Smart Meter S1", "149.00", "In stock"), ("Smart Meter S2", "189.50", "In stock"),
    ("CT Clamp", "24.99", "Out of stock"), ("Gateway Hub", "99.00", "In stock"),
    ("Solar Monitor", "219.00", "In stock"), ("Pulse Reader", "39.90", "Out of stock"),
    ("Water Meter W1", "129.00", "In stock"), ("Display Unit", "59.00", "In stock"),
]
PER_PAGE = 3
ROBOTS_TXT = "User-agent: *\nDisallow: /admin\nCrawl-delay: 1\n"


def render_page(page):
    items = PRODUCTS[(page - 1) * PER_PAGE: page * PER_PAGE]
    cards = "\n".join(
        f'<div class="product"><h2 class="name">{name}</h2>'
        f'<span class="price">₹{price}</span><span class="stock">{stock}</span></div>'
        for name, price, stock in items)
    last = (len(PRODUCTS) + PER_PAGE - 1) // PER_PAGE
    nxt = f'<a class="next" href="/catalogue?page={page + 1}">Next</a>' if page < last else ""
    return f"<html><body><h1>Catalogue page {page}</h1>{cards}<nav>{nxt}</nav></body></html>"


class FakeShop(BaseHTTPRequestHandler):
    seen_agents = []

    def do_GET(self):
        FakeShop.seen_agents.append(self.headers.get("User-Agent"))
        if self.path == "/robots.txt":
            body, ctype = ROBOTS_TXT, "text/plain"
        elif self.path.startswith("/catalogue"):
            page = int(self.path.split("page=")[1]) if "page=" in self.path else 1
            body, ctype = render_page(page), "text/html; charset=utf-8"
        else:
            self.send_error(404)
            return
        data = body.encode()
        self.send_response(200)
        self.send_header("Content-Type", ctype)
        self.send_header("Content-Length", str(len(data)))
        self.end_headers()
        self.wfile.write(data)

    def log_message(self, *args):
        pass


def scrape(start_url, session, robots):
    rows, url, pages = [], start_url, 0
    while url:
        if not robots.can_fetch(USER_AGENT, url):
            print(f"robots.txt disallows {url}, stopping")
            break
        resp = session.get(url, timeout=5)
        resp.raise_for_status()
        soup = BeautifulSoup(resp.text, "html.parser")
        pages += 1
        for card in soup.select("div.product"):
            rows.append({
                "name": card.select_one(".name").get_text(strip=True),
                "price": Decimal(card.select_one(".price").get_text(strip=True).lstrip("₹")),
                "in_stock": card.select_one(".stock").get_text(strip=True) == "In stock",
            })
        link = soup.select_one("a.next")
        url = urljoin(url, link["href"]) if link else None
        if url:
            time.sleep(DELAY_SECONDS)  # polite delay between pages
    return rows, pages


def main() -> None:
    print("Topic: web scraping with requests + BeautifulSoup")
    server = ThreadingHTTPServer(("127.0.0.1", 0), FakeShop)
    threading.Thread(target=server.serve_forever, daemon=True).start()
    base = f"http://127.0.0.1:{server.server_port}"

    robots = urllib.robotparser.RobotFileParser(f"{base}/robots.txt")
    robots.read()
    print(f"robots.txt: /catalogue allowed = {robots.can_fetch(USER_AGENT, base + '/catalogue')}, "
          f"/admin allowed = {robots.can_fetch(USER_AGENT, base + '/admin')}, "
          f"crawl delay = {robots.crawl_delay(USER_AGENT)}s (the lesson uses {DELAY_SECONDS}s to stay fast)")

    with requests.Session() as session:
        session.headers["User-Agent"] = USER_AGENT
        rows, pages = scrape(f"{base}/catalogue?page=1", session, robots)

    print(f"\nscraped {len(rows)} products from {pages} pages:")
    print(f"  {'name':<16}{'price':>9}  in stock")
    for row in rows:
        print(f"  {row['name']:<16}{row['price']:>9}  {'yes' if row['in_stock'] else 'no'}")
    in_stock = [r for r in rows if r["in_stock"]]
    print(f"in stock: {len(in_stock)}, total value of in-stock items: ₹{sum(r['price'] for r in in_stock)}")
    print(f"User-Agent the server saw: {FakeShop.seen_agents[-1]}")
    assert len(rows) == len(PRODUCTS) and pages == 3

    with tempfile.TemporaryDirectory() as tmp:
        out = Path(tmp) / "products.csv"
        with out.open("w", newline="", encoding="utf-8") as f:
            writer = csv.DictWriter(f, fieldnames=["name", "price", "in_stock"])
            writer.writeheader()
            writer.writerows(rows)
        lines = out.read_text(encoding="utf-8").splitlines()
        print(f"wrote {out.name} ({len(lines)} lines), first data row: {lines[1]}")

    server.shutdown()
    server.server_close()


if __name__ == "__main__":
    main()
