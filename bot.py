import asyncio
from playwright.async_api import async_playwright
from datetime import datetime

async def main():
    topic = input("Search Wikipedia for: ")

    async with async_playwright() as p:
        browser = await p.chromium.launch(headless=False)
        page = await browser.new_page()

        print(f"Searching for '{topic}'...")
        await page.goto("https://www.wikipedia.org")
        await page.fill('input[name="search"]', topic)
        await page.click('button[type="submit"]')
        await page.wait_for_load_state("networkidle")

        paragraphs = await page.locator("p").all()
        intro = ""
        for p in paragraphs:
            text = await p.inner_text()
            if len(text) > 50:
                intro = text
                break

        print("\n--- Wikipedia says ---")
        print(intro)
        print("---------------------\n")

        # Save to file
        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        with open("search_history.txt", "a", encoding="utf-8") as f:
            f.write(f"Date: {timestamp}\n")
            f.write(f"Topic: {topic}\n")
            f.write(f"Result: {intro}\n")
            f.write("-" * 50 + "\n\n")

        print("Result saved to search_history.txt!")

        await asyncio.sleep(3)
        await browser.close()

asyncio.run(main())