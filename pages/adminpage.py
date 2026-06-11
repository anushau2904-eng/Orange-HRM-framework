from playwright.sync_api import expect

class AdminPage:
    def __init__(self,page):
        self.page = page        
        self.admin_menu=page.locator("a[href*='viewAdminModule']")
        self.adding_user = page.get_by_role("button" , name= "Add")
        self.user_role = page.locator(".oxd-select-text").nth(0)
        self.status = page.locator(".oxd-select-text").nth(1)
        self.emp_name = page.get_by_placeholder("Type for hints...")        
        self.user_name = page.locator("input.oxd-input").nth(1)
        self.pwd = page.locator("input[type='password']").nth(0)
        self.confirm_pwd = page.locator("input[type='password']").nth(1)
        self.save_button= page.get_by_role("button" , name = "Save")
        self.cancel_button= page.get_by_role("button" , name = "Cancel")
        self.user_search = page.locator("input.oxd-input").nth(1)
        self.serach_button=page.get_by_role("button" , name = "Search")
        self.Confirm_Delete_button= page.get_by_role("button", name = " Yes, Delete")
        
    
    def navigate_to_admin(self):
       self.admin_menu.click()

    def add_button(self):
        self.adding_user.click()

    def select_employee(self, empname):
        self.emp_name.fill(empname)
        dropdown = self.page.locator("[role='listbox']")
        expect(dropdown).to_be_visible()
        dropdown.locator("div").first.click()
        
    def add_user(self,userrole,status,empname,username,pwd):
        self.user_role.click()
        self.page.get_by_role("option", name=userrole).click()
        self.status.click()
        self.page.get_by_role("option", name=status).click()
        self.select_employee(empname)
        self.user_name.fill(username)
        self.pwd.fill(pwd)
        self.confirm_pwd.fill(pwd)
        self.save_button.click()
    
    def search_user(self,username):
        self.user_search.fill(username)
        self.serach_button.click()

    def get_user_row(self,username):
        return self.page.locator(f"//div[@role='row'][.//*[contains(text(),'{username}')]]")

    def verify_user_exists(self, username):
        return self.get_user_row(username)
    
    def delete_user(self,username):
        row=self.get_user_row(username)
        expect(row).to_be_visible()
        row.locator("button").first.click()

    def confirm_delete(self):
        expect(self.Confirm_Delete_button).to_be_visible()
        self.Confirm_Delete_button.click()    
    
        
    
        

    

#   self.user_role.click()
#     self.page.get_by_text(userrole, exact=True).click()

#     # Status dropdown
#     self.status.click()
#     self.page.get_by_text(status, exact=True).click()
