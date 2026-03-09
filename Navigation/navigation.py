import playwright
from playwright.sync_api import Playwright



supported_browsers= ['chromium', 'firefox', 'webkit']

def load_main_page (playwright: Playwright, browser_to_use='chromium',langauge=''):
    if browser_to_use is None: browser_to_use = 'chromium'
    if browser_to_use not in supported_browsers:
        raise ValueError(
            f"Unsupported browser: '{browser_to_use}'. "
            f"Supported browser: {', '.join(supported_browsers)}"
        )
    try:
        browser_type = getattr(playwright, browser_to_use)
        browser = browser_type.launch(headless=True)
    except AttributeError:
        raise RuntimeError(
            f"Can't find browser - '{browser_to_use}' in Playwright. May be it not installed in your Playwright package."
        )
    context = browser.new_context()
    page = context.new_page()
    if langauge == "ee": langauge = ""
    page.goto(f'https://www.cooppank.ee/{langauge}')
    return page, context, browser