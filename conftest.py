import pytest
from playwright.sync_api import sync_playwright
import os
from datetime import datetime

@pytest.fixture
def page():
    with sync_playwright() as p:
            browser = p.chromium.launch(headless=False,slow_mo= 2000, args=["--lang=en-US"])
            context = browser.new_context()
            page = context.new_page()
            yield page
            context.close()
            browser.close()

@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):

    outcome = yield
    report = outcome.get_result()

    if report.when == "call" and report.failed:

        page = item.funcargs.get("page")

        if page:

            os.makedirs("screenshots/failures", exist_ok=True)

            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")

            page.screenshot(
                path=f"screenshots/failures/{item.name}_{timestamp}.png",
                full_page=True
            )


