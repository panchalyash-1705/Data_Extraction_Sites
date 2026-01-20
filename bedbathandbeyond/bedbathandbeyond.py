from playwright.sync_api import sync_playwright
import time
import random
from playwright_stealth import stealth_sync
import json


def bypass_anti_bot():
    """Use stealth techniques to bypass anti-bot detection"""
    with sync_playwright() as p:
        # Use a real Chrome/Edge browser instead of Chromium
        browser = p.chromium.launch(
            headless=False,  # Always start with visible browser
            executable_path=r"C:\Program Files\Google\Chrome\Application\chrome.exe",  # Path to real Chrome
            args=[
                '--disable-blink-features=AutomationControlled',
                '--disable-features=IsolateOrigins,site-per-process',
                '--disable-site-isolation-trials',
                '--disable-web-security',
                '--disable-features=BlockInsecurePrivateNetworkRequests',
                '--disable-component-update',
                '--disable-default-apps',
                '--disable-background-networking',
                '--no-first-run',
                '--no-default-browser-check',
                '--disable-sync',
                '--disable-translate',
                '--disable-extensions',
                '--disable-background-timer-throttling',
                '--disable-renderer-backgrounding',
                '--disable-backgrounding-occluded-windows',
                '--disable-breakpad',
                '--disable-client-side-phishing-detection',
                '--disable-crash-reporter',
                '--disable-dev-shm-usage',
                '--disable-hang-monitor',
                '--disable-ipc-flooding-protection',
                '--disable-popup-blocking',
                '--disable-prompt-on-repost',
                '--disable-sync',
                '--metrics-recording-only',
                '--safebrowsing-disable-auto-update',
                '--password-store=basic',
                '--use-mock-keychain',
                '--disable-dev-shm-usage',
                '--disable-webgl',
                '--disable-threaded-animation',
                '--disable-threaded-scrolling',
                '--disable-in-process-stack-traces',
                '--disable-histogram-customizer',
                '--disable-gl-extensions',
                '--disable-composited-antialiasing',
                '--disable-canvas-aa',
                '--disable-3d-apis',
                '--disable-accelerated-2d-canvas',
                '--disable-accelerated-jpeg-decoding',
                '--disable-accelerated-mjpeg-decode',
                '--disable-app-list-dismiss-on-blur',
                '--disable-accelerated-video-decode',
                '--user-agent=Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36'
            ]
        )

        # Create context with realistic settings
        context = browser.new_context(
            viewport={'width': 1920, 'height': 1080},
            user_agent='Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36',
            locale='en-US',
            timezone_id='America/New_York',
            geolocation={'latitude': 40.7128, 'longitude': -74.0060},  # New York
            permissions=['geolocation'],
            color_scheme='light',
            device_scale_factor=1,
            has_touch=False,
            is_mobile=False,
            java_script_enabled=True,
            accept_downloads=False,
            ignore_https_errors=True,
            bypass_csp=True,
            extra_http_headers={
                'Accept': 'text/html,application/xhtml+xml,application/xml;q=0.9,image/webp,image/apng,*/*;q=0.8,application/signed-exchange;v=b3;q=0.7',
                'Accept-Language': 'en-US,en;q=0.9',
                'Accept-Encoding': 'gzip, deflate, br',
                'Connection': 'keep-alive',
                'Upgrade-Insecure-Requests': '1',
                'Sec-Fetch-Dest': 'document',
                'Sec-Fetch-Mode': 'navigate',
                'Sec-Fetch-Site': 'none',
                'Sec-Fetch-User': '?1',
                'Cache-Control': 'max-age=0',
            }
        )

        # Add stealth to the page
        page = context.new_page()
        stealth_sync(page)

        # Add common cookies before navigation
        context.add_cookies([
            {
                'name': 'cookieConsent',
                'value': 'true',
                'domain': '.bedbathandbeyond.com',
                'path': '/'
            }
        ])

        # Navigate to homepage first (important!)
        print("Navigating to homepage first...")
        page.goto('https://www.bedbathandbeyond.com', wait_until='networkidle', timeout=60000)
        time.sleep(5)  # Wait for homepage to load

        # Interact like a human
        page.mouse.move(100, 100)
        time.sleep(1)
        page.mouse.move(200, 200)
        time.sleep(1)

        # Click on a category or search
        try:
            # Try to find and click furniture category
            page.locator('text=Furniture').first.click(timeout=5000)
            time.sleep(3)
        except:
            print("Could not find furniture link, continuing...")

        # Now navigate to the target page
        target_url = "https://www.bedbathandbeyond.com/c/furniture/living-room-furniture?t=24359"
        print(f"Navigating to target: {target_url}")

        page.goto(target_url, wait_until='networkidle', timeout=60000)

        # Add human-like delays
        time.sleep(random.uniform(2, 4))

        # Scroll like a human
        for i in range(3):
            page.evaluate('window.scrollBy(0, 500)')
            time.sleep(random.uniform(0.5, 1.5))

        time.sleep(3)

        # Check if we got blocked
        page_content = page.content()
        if 'access denied' in page_content.lower() or 'blocked' in page_content.lower():
            print("Still blocked! Trying alternative approach...")
            page.screenshot(path='blocked_page.png')

            # Try with different referrer
            page.set_extra_http_headers({
                'Referer': 'https://www.google.com/'
            })
            page.reload()
            time.sleep(5)

        # Take screenshot to see what's loaded
        page.screenshot(path='final_page.png')

        # Get page content
        html = page.content()

        # Save for analysis
        with open('page_content.html', 'w', encoding='utf-8') as f:
            f.write(html)

        print(f"Page title: {page.title()}")
        print(f"Content length: {len(html)}")

        # Try to extract data
        extract_data(page)

        browser.close()


def extract_data(page):
    """Try to extract product data from the page"""
    print("\nTrying to extract product data...")

    # Method 1: Look for JSON data in script tags
    script_tags = page.locator('script[type="application/ld+json"]').all()
    for script in script_tags:
        try:
            content = script.text_content()
            if content and 'product' in content.lower():
                print("Found product JSON-LD data")
                # Parse and extract
                data = json.loads(content)
                if isinstance(data, dict) and data.get('@type') == 'Product':
                    print(f"Product: {data.get('name')} - ${data.get('offers', {}).get('price')}")
        except:
            continue

    # Method 2: Look for product elements
    product_selectors = [
        '[data-testid*="product"]',
        '[class*="product-card"]',
        '.product-tile',
        '.product-item'
    ]

    for selector in product_selectors:
        try:
            products = page.locator(selector).all()
            if products:
                print(f"\nFound {len(products)} products with selector: {selector}")
                for i, product in enumerate(products[:3]):  # Show first 3
                    try:
                        text = product.text_content()
                        print(f"\nProduct {i + 1}:")
                        print(text[:200] + "..." if len(text) > 200 else text)
                    except:
                        pass
                break
        except:
            continue


if __name__ == "__main__":
    bypass_anti_bot()