from selenium import webdriver

def test_login_ai_agent():
    options = webdriver.ChromeOptions()
    driver = webdriver.Remote(
        command_executor="https://hub.browserstack.com/wd/hub",
        options=options
    )

    # Step 1 – Open site
    driver.get("https://www.saucedemo.com")

    # Step 2 – AI Agent steps
    driver.execute_script('browserstack_executor: {"action": "ai", "arguments": ["Type standard_user in the Username input box"]}')
    driver.execute_script('browserstack_executor: {"action": "ai", "arguments": ["Type secret_sauce in the Password input box"]}')
    driver.execute_script('browserstack_executor: {"action": "ai", "arguments": ["Click the Login button"]}')
    driver.execute_script('browserstack_executor: {"action": "ai", "arguments": ["Verify that the Products page is visible"]}')

    driver.quit()

test_login_ai_agent()