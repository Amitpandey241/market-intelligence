from selenium import webdriver
import random

# def get_driver():
#     options = webdriver.ChromeOptions()
#     options.add_argument("--disable-blink-features=AutomationControlled")
#     options.add_argument("--start-maximized")

#     agents = [
#         "Mozilla/5.0 (Windows NT 10.0; Win64; x64)",
#         "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7)"
#     ]
#     options.add_argument(f"user-agent={random.choice(agents)}")
#     return webdriver.Chrome(options=options)

def get_driver():
    options = webdriver.ChromeOptions()
    options.add_argument("--disable-blink-features=AutomationControlled")
    options.add_argument("--window-size=375,812")  # Mobile viewport

    options.add_argument(
        "user-agent=Mozilla/5.0 (iPhone; CPU iPhone OS 15_0 like Mac OS X)"
    )

    return webdriver.Chrome(options=options)