import json
import pytest
from pathlib import Path
from playwright.sync_api import Playwright, expect
from Navigation.navigation import load_main_page
from Utils.cases_generation import get_test_data

base_path = Path(__file__).parent
json_path = base_path.parent / "Localizations" / "main_menu_localizations.json"
params, ids = get_test_data()

with open(json_path, "r", encoding="utf-8") as f:
    MENU_DATA = json.load(f)


@pytest.mark.parametrize("br_name, lang_code", params, ids=ids)
def test_localization(playwright: Playwright, br_name, lang_code):
    """
    This test checks:
    * Translations in menu corresponds with expected.
    * Menu have all 6 elements.
    """
    page, context, browser = load_main_page(playwright, br_name, lang_code)

    li_elements = page.locator("ul.header-segment__list li.header-segment__item")

    expect(li_elements).to_have_count(6)

    expected_localization = MENU_DATA[lang_code]

    actual_items = li_elements.all_text_contents()
    actual_items = [item.strip() for item in actual_items]

    assert actual_items == expected_localization, \
        f"Error in {lang_code}. Expected {expected_localization}, but got {actual_items}"
    context.close()
    browser.close()
