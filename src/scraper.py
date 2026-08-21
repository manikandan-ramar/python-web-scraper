import logging

logger = logging.getLogger(__name__)

from playwright.async_api import async_playwright

async def scrape_a_web_page(webpage):
    print("Starting the Python Web Scraper")
    page_title = ""

    logger.info("starts scrape for %s", webpage)
    
    async with async_playwright() as p:
        browser = await p.chromium.launch()
        page = await browser.new_page()
        await page.goto("https://google.com")
        page_title = await page.title()
        await browser.close()
        logger.info("ends scrape")

    return page_title