from playwright.sync_api import expect
from pages.loginpage import LoginPage
from utils.configreader import configReader
from pages.adminpage import AdminPage
from utils.excelreader import ExcelReader
from utils.screenshots_util import ScreenshotUtil
from utils.logger import get_logger

logger = get_logger()

# def test_login(page):
#     page.goto(configReader.get_url())
#     login = LoginPage(page)
#     login.login("Admin","admin123")

def test_admin(page):
    users = ExcelReader.get_user_data(r"D:\python\notes-api\learning\realtime\testdata\userdata.xlsx")
    logger.info("launching the application")
    page.goto(configReader.get_url())
    expect(page.get_by_placeholder("Username")).to_be_visible()
    login = LoginPage(page)
    login.login("Admin", "admin123")
    expect(page.get_by_role("heading",name="Dashboard")).to_be_visible()
    logger.info("login sucessfull")

    admin =AdminPage(page)
    admin.navigate_to_admin()
    expect(admin.adding_user).to_be_visible()
    logger.info("Navigated to admin page sucessfully")
    admin.add_button()
    for user in users:
        try:
            admin.add_user(user["role"],
                    user["status"],
                    user["employee_name"],
                    user["username"],
                    user["password"])
        
            expect(admin.adding_user).to_be_visible()
            logger.info(f"user {user['username']} created sucessfully")
        except Exception as e:
            logger.error(f"failed to create  {user['username']} :{e}")
            raise
        
        admin.search_user(user["username"])
        # admin.verify_user_exists(user["username"])
        expect(admin.verify_user_exists(user["username"])).to_be_visible()
        ScreenshotUtil.capture(page,f"usercreated_{user['username']}")
        admin.delete_user(user["username"])
        admin.confirm_delete()
        admin.search_user(user["username"])
        expect(admin.get_user_row(user["username"])).to_have_count(0)
        logger.info(f"user {user['username']} deleted sucessfull")
        
    

    

    

    