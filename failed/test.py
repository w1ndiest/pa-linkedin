from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
import time
import pandas as pd

# Function to initiate a selenium webdriver
def get_driver():
    options = webdriver.ChromeOptions()
    options.add_argument("--headless")  # Run in background mode
    driver = webdriver.Chrome(options=options)
    return driver

# Function to extract LinkedIn profiles based on positions
def get_linkedin_profiles(company_name, hiring_positions):
    driver = get_driver()
    
    base_url = "https://www.linkedin.com/company/{}/people".format(company_name)
    driver.get(base_url)
    time.sleep(5)  # Wait for the page to load
    
    profile_links = []
    
    # Try to find profile links for each hiring position
    for position in hiring_positions:
        try:
            search_box = driver.find_element(By.XPATH, '//input[@placeholder="Search"]')
            search_box.clear()
            search_box.send_keys(position)
            search_box.send_keys(Keys.RETURN)
            time.sleep(3)
            
            # Check for search results
            results = driver.find_elements(By.XPATH, '//a[contains(@href, "linkedin.com/in/")]')
            for result in results:
                profile_links.append(result.get_attribute("href"))
        
        except Exception as e:
            print(f"Error with position {position}: {e}")
            continue
    
    driver.quit()
    return profile_links

# Function to create a dataframe from the list of companies and positions
def create_company_profile_data(company_list):
    data = []

    for company in company_list:
        company_name = company['Company Name']
        positions = company['Hiring Positions']
        
        linkedin_profiles = get_linkedin_profiles(company_name, positions)
        
        for profile in linkedin_profiles:
            data.append([company_name, positions, profile])
    
    # Create a DataFrame
    df = pd.DataFrame(data, columns=["Company Name", "Hiring Position", "LinkedIn Profile"])
    return df

# Sample company list (replace with actual data)
company_list = [
    {"Company Name": "gravwell", "Hiring Positions": ["Customer Success Architect", "VP of Marketing"]},
    # Add more companies here
]

# Get LinkedIn profiles
df = create_company_profile_data(company_list)
print(df)

# Save to CSV or Excel
df.to_csv('company_profiles.csv', index=False)
