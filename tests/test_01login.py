
import pytest

from pages.login import login

@pytest.mark.smoke
def test_login(page):
    obj = login(page)
    obj.login()