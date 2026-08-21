# Python Web Scraper

A simple web page scraper project built with Python and Playwright.

## Setup

1. Install the project dependencies:

   ```sh
   make install
   ```

2. Activate the virtual environment:

   ```sh
   source .venv/bin/activate
   ```

3. Install the Chromium browser required by Playwright:

   ```sh
   playwright install chromium
   ```

4. Run the scraper:

   ```sh
   make run
   ```

## Other Commands

Update `requirements.txt` with the installed packages:

```sh
make freeze
```

Remove the virtual environment:

```sh
make clean
```
