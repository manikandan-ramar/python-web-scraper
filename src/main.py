import logging

from fastapi import FastAPI
from .scraper import scrape_a_web_page

logging.basicConfig(level=logging.DEBUG)

app = FastAPI()

@app.get("/")
async def test_service(page: str):
    result = await scrape_a_web_page(page)
    return { "message": "Test passed!", "title": result }
