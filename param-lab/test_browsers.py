import pytest

@pytest.fixture(params={"chrome", "firefox", "safari"})
def browser(request):
    browser_name = request.param
    print(f"\n [setup] Launching {browser_name} browser")
    yield browser_name
    print(f"\n [teardown] Closing {browser_name} browser")

def test_page_load(browser):
    assert browser is not None
def test_button_clickable(browser):
    assert len(browser) > 0
      