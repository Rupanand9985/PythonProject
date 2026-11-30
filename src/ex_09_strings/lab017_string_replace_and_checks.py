# 🔁 Lab 017: Replace and Checks
# message = "Test failed on Chrome"
# print(message.replace("failed", "passed"))
# print(message)    # 🤔 did the original change? (remember: strings can't be changed!)

# page_title = "Amazon.in: Online Shopping"
# print("Amazon" in page_title)
# print("amazon" in page_title)    # 🤔 guess! (case-sensitive)
# print("Flipkart" not in page_title)
#
# url = "https://www.amazon.in/cart"
# print(url.startswith("https"))
# print(url.endswith("/cart"))
# print(url.count("a"))
# print(url.find("amazon"))
# print(url.find("flipkart"))      # 🤔 what does -1 mean?

# website_price = "₹1,499.00"
# clean_price = website_price.replace("₹", "").replace(",", "")
# price_number = float(clean_price)
# print(price_number * 2)

# Lab 017's mini challenge: the URL validator 🌐
# url = input("Enter a URL: ").strip()
# is_secure = url.startswith("https://")
# has_dot = "." in url
# no_spaces = " " not in url
# url = url.rstrip("/")   # https://amazon.in/  ->  https://amazon.in
# print(f"Secure: {is_secure}")
# print(f"Has domain dot: {has_dot}")
# print(f"No spaces: {no_spaces}")
# is_valid_url = is_secure and has_dot and no_spaces
# print(f"Valid URL: {is_valid_url}")