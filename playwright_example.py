import json
import asyncio
from playwright.async_api import async_playwright

async def main():
    async with async_playwright() as p:
        browser = await p.chromium.launch(headless=False)
        page = await browser.new_page()
        await page.goto("https://www.goodreads.com/quotes")

        r = page.locator("div.quoteText")
        texts = await r.all_inner_texts()

        records =[]

        for text in texts:
            *quote, authorOrTitle = text.splitlines()

            quote = '\n'.join(quote)
            authorOrTitle = authorOrTitle[2:]

            records.append({
                "quote": quote,
                "authorOrTitle": authorOrTitle
            })

        with open("quotes.json", 'w', encoding="utf-8") as f:
            json.dump(records, f, ensure_ascii=False, indent=2)

        await browser.close()

asyncio.run(main())
