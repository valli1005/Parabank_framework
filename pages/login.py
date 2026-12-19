class login:
    def __init__(self,page):
        self.page = page
        self.username = page.locator('//input[@name="username"]')
        self.password = page.locator('//input[@name="password"]')
        self.lognbtn = page.locator('//input[@type="submit"]')

    def login(self):
        self.username.type("valli106")
        self.password.type("Tinku@12345")
        self.lognbtn.click()
        self.page.wait_for_load_state("load")
        