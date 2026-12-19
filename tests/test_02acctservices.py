

import pytest

from pages.accountservices import acctservices


@pytest.mark.smoke
def test_acctservices(page):
    obj = acctservices(page)
    obj.openNewAcct()

@pytest.mark.smoke
def test_acctoverview(page):
    obj = acctservices(page)
    obj.acctOverview()