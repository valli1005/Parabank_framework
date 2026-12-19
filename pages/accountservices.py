class acctservices:
    def __init__(self, page):
        self.page = page
        #OpenNewAccount
        self.OpenNewAcct = page.locator('//a[text()="Open New Account"]')
        self.AcctType = page.locator('//select[@id="type"]')
        self.AmtNewAcct = page.locator('//select[@id="fromAccountId"]')
        self.account_no = self.AmtNewAcct.locator("option")
        self.NewAcctBtn = page.locator('//input[@class="button"]')
        self.AcctOV = page.locator('//a[@href="overview.htm"]')
        self.Acctclick = page.locator('(//a[contains(@href, "activity.htm?id=")])[1]')
        self.ActivityPeriod = page.locator('//select[@id="month"]')
        self.AccountType = page.locator('//select[@id="transactionType"]')
        self.GoBtn = page.locator('//input[@class="button"]')
        self.Transactionlink = page.locator('(//a[text()="Funds Transfer Sent"])[1]')

    def openNewAcct(self):
        self.OpenNewAcct.click()
        self.AcctType.select_option("SAVINGS")
        account_no = self.AmtNewAcct.locator("option").first.get_attribute("value")
        self.AmtNewAcct.select_option(account_no)
        self.NewAcctBtn.click()
        self.page.wait_for_timeout(5000)

    def acctOverview(self):
        self.AcctOV.click()
        self.Acctclick.click()
        self.page.wait_for_load_state("load")
        self.ActivityPeriod.select_option("December")
        self.AccountType.select_option("All")
        self.GoBtn.click()
        self.page.wait_for_load_state("load")
        self.Transactionlink.click()
        self.page.wait_for_timeout(5000)



