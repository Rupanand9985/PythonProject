# expected_menu = ["Home", "Products", "Cart", "Orders"]
# actual_menu = ["Home", "Product", "Cart", "Order"]
#
# for number, (expected, actual) in enumerate(zip(expected_menu, actual_menu), start=1):
#     if expected == actual:
#         print(f"{number}. ✅ {expected}")
#     else:
#         print(f"{number}. ❌ expected '{expected}' but found '{actual}'")

# # A
# for n, browser in enumerate(["Chrome", "Edge"]):
#     print(n, browser)
#
# # B
# for n, browser in enumerate(["Chrome", "Edge"], start=2):
#     print(n, browser)
#
# # C
# for test, status in zip(["TC_1", "TC_2", "TC_3"], ["pass", "fail"]):
#     print(test, status)

# steps = ["Open browser", "Enter username", "Enter password", "Click login"]
#
# for number, step in enumerate(steps, start=1):
#     print(f"Step {number}: {step}")
#
# page_prices = ["₹1,299", "₹499", "₹2,150", "₹99"]
#
# clean_price = []
# for price in page_prices:
#     number = int(price.replace("₹", "") .replace(",", ""))
#     clean_price.append(number)
#
# print(f"Clean price: {clean_price}")
# print(f"Total: {sum(clean_price)}")
# print(f"Most Expensive: {max(clean_price)}")

# results = ["iPhone 15", "Samsung Phone", "Phone Case", "Laptop Bag", "Smartphone Stand"]
#
# search_word = "phone"
# relevant_count = 0
# irrelevant = []
#
# for number, result in enumerate(results, start=1):
#     if search_word in result.lower():
#       print(f"{number}. {result}")
#       relevant_count += 1
#
#     else:
#       print(f"{number}. {result} irrelevant")
#       irrelevant.append(result)
#
# print(f"Relevant:{relevant_count} of {len(results)} ")
# print(f"Irrelevant results:{irrelevant}")