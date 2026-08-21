# Python Web Scraper

A FastAPI service that uses Playwright to scrape web pages.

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

4. Start the development server:

   ```sh
   make dev
   ```

The API is available at `http://localhost:3000`. Scrape a page by passing its
URL as the `page` query parameter:

```sh
curl "http://localhost:3000/?page=https://example.com"
```

To start the server without auto-reload, use:

```sh
make start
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
