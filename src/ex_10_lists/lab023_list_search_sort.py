# Searching
# menu = ["Home", "Products", "Cart", "Orders", "Logout"]
#
# print("Cart" in menu)
# print("Wishlist" in menu)
# print("Wishlist" not in menu)
# print(menu.index("Cart"))
# print(menu.index("Wishlist"))

# Counting
# results = ["pass", "fail", "pass", "pass", "skip", "fail"]
# print(results.count("pass"))
# print(results.count("fail"))
# print(results.count("blocked"))    # 🤔 not there, error or 0?

# .sort() vs sorted()

# prices = [499, 99, 1299, 249]
#
# sorted_prices = sorted(prices)
# print(sorted_prices)     # 🤔
# print(prices)            # 🤔 did the original change?
#
# prices.sort()
# print(prices)            # 🤔 now?

# Descending and text sorting
# prices = [499, 99, 1299, 249]
# print(sorted(prices, reverse=True))     # high ➡️ low
#
# names = ["mouse", "Keyboard", "cable", "Monitor"]
# print(sorted(names))                    # 🤔 guess! Watch the capitals
# print(sorted(names, key=str.lower))     # 🤔 ignore capital

# The sort verification test ⭐⭐

# Prices shown on the page after clicking "Sort: Low to High"
# displayed_prices = [1299, 899, 999, 499, 99]
#
# expected_prices = sorted(displayed_prices, reverse=True)
#
# is_sorted = displayed_prices == expected_prices
# print ( f"Sorted high to low: {is_sorted}")
#
# if not is_sorted:
#     print(f"Expected: {expected_prices}")
#     print(f"Actual: {displayed_prices}")
#
# assert is_sorted, "Sort 'High to Low' is broken"

#
# usernames = [" anand_qa", "ADMIN", "test user", "", "guest01 "]
# valid_count = 0
#
# for user in usernames:
#     clean = user.strip().lower()
#     if clean != "" and " " not in clean:
#         print(f" {user} is an valid username")
#         valid_count += 1
#     else:
#         print(f" {user} is an invalid username")
#
# print(f"Valid: {valid_count}/{len(usernames)}")
#
# displayed_prices = [99, 249, 499, 1299]       # what the page shows
#
# expected_prices = sorted(displayed_prices)    # my own sorted copy
#
# if displayed_prices == expected_prices:       # Decide 🤔
#     print("Sort works ✅")
# else:
#     print("Sort is broken ❌")
#     print(f"Expected: {expected_prices}")
#     print(f"Actual:   {displayed_prices}")

# menu = ["Home", "Products", "Cart", "Logout"]
# results = ["pass", "fail", "pass", "fail", "pass"]
# prices = [499, 99, 1299, 249]
#
# print("Cart" in menu)                 # A
# print("cart" in menu)                 # B
# print(menu.index("Cart"))             # C
# print(results.count("fail"))          # D
# print(sorted(prices))                 # E
# print(prices)                         # F (after E!)
# print(sorted(prices, reverse=True))   # G
# print(prices.sort())                  # H

# menu = ["Home", "Products", "Cart", "Orders", "Logout"]
#
# if "Logout" in menu:
#     print("Logout link present ✅")
#
# if "Wishlist" not in menu:
#     print("Wishlist missing ⚠️")
#
# print(f"Menu has {len(menu)} items")
# print(f"Cart is item number {menu.index("Cart") + 1}")

product_names = ["cable", "Keyboard", "monitor", "Mouse"]

expected = sorted(product_names, key=str.lower)

print(f"Expected sorted: {expected}")
print(f"Actual: {product_names}")
print (f"Sorted A_Z (ignoring case) : {product_names == expected}")


