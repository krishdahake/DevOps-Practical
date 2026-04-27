from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import Select

def test_pipeline_form():
    driver = webdriver.Chrome()
    driver.get("http://localhost:8080")

    # Fill out fields
    driver.find_element(By.ID, "name").send_keys("John Doe")
    driver.find_element(By.ID, "email").send_keys("john@example.com")
    driver.find_element(By.ID, "phone").send_keys("1234567890")
    driver.find_element(By.ID, "company").send_keys("DevOps Corp")
    
    # Select Role from dropdown
    role_dropdown = Select(driver.find_element(By.ID, "role"))
    role_dropdown.select_by_visible_text("DevOps Engineer")

    # Submit
    driver.find_element(By.ID, "submitBtn").click()

    # Verify result
    status_text = driver.find_element(By.ID, "status").text
    assert "Success! Test passed for John Doe (DevOps Engineer)" in status_text
    print("Selenium CI Test: PASSED")
    driver.quit()

if __name__ == "__main__":
    test_pipeline_form()
