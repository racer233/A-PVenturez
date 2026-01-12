
from playwright.sync_api import sync_playwright
import os

def run():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        page = browser.new_page()

        # Navigate to the local file
        file_path = os.path.abspath("index.html")
        page.goto(f"file://{file_path}")

        # Verify title to ensure page loaded
        print(f"Page title: {page.title()}")

        # Check for preconnect tags
        preconnect_tags = page.locator("link[rel='preconnect']").all()
        print(f"Found {len(preconnect_tags)} preconnect tags")

        for i, tag in enumerate(preconnect_tags):
            href = tag.get_attribute("href")
            print(f"Preconnect tag {i+1}: {href}")

        # Check for dns-prefetch tags
        prefetch_tags = page.locator("link[rel='dns-prefetch']").all()
        print(f"Found {len(prefetch_tags)} dns-prefetch tags")

        for i, tag in enumerate(prefetch_tags):
            href = tag.get_attribute("href")
            print(f"DNS-prefetch tag {i+1}: {href}")

        # Take a screenshot to verify layout hasn't broken (though these are head tags)
        page.screenshot(path="verification/screenshot.png")
        print("Screenshot saved to verification/screenshot.png")

        browser.close()

if __name__ == "__main__":
    run()
