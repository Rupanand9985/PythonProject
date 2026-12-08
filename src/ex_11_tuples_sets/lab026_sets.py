# tags = {"smoke", "login", "smoke", "regression", "login"}
# print(tags)    # {'smoke', 'login', 'regression'}  (order may differ!)

# expected_menu = ["Home", "Products", "Cart", "Orders", "Help"]
# actual_menu = ["Home", "Products", "Cart", "Offers"]
#
# expected = set(expected_menu)
# actual = set(actual_menu)
#
# missing = expected - actual
# extra = actual - expected
# common = expected & actual
#
# print(f"Missing from page: {missing}")
# print(f"Unexpected on page: {extra}")
# print(f"Correct items: {common}")
#
# numbers = [4, 9, 2, 9, 7, 4]
#
# print(set(numbers))                    # A
# print(len(numbers))                    # B
# print(len(set(numbers)))               # C
#
# colors = {"red", "blue"}
# colors.add("green")
# colors.add("red")
# print(len(colors))                     # D
#
# print("blue" in colors)                # E
#
# empty1 = {}
# empty2 = set()
# print(type(empty1), type(empty2))      # F
#
# # print(colors[0])                       # G (careful!)
#
# results = ["iPhone 15", "Phone Case", "iPhone 15", "Charger"]
#
# unique_results = set(results)
#
# if len(results) != len(unique_results):
#     print("Duplicate results found ❌")
# else:
#     print("No duplicates ✅")
#
# print(f"{len(results)} results, {len(unique_results)} unique")
#
# monday_run = {"Chrome", "Firefox", "Edge"}
# tuesday_run = {"Chrome", "Safari"}
#
# print(f"Tested on both days: {monday_run & tuesday_run}")
# print(f"Tested on any day: {monday_run | tuesday_run}")
# print(f"Only on Monday: {monday_run - tuesday_run}")

# numbers = [4, 9, 2, 9, 7, 4, 1]
#
# unique = set(numbers)
# print(unique)
#
# unique_sorted = sorted(unique)
# print(unique_sorted)

# numbers = [4, 9, 2, 7, 4]
#
# unique = []                      # 🧺 empty basket BEFORE
#
# for n in numbers:                # 🔁 for each number
#     if n not in unique:          # 🤔 is it new?
#         unique.append(n)         # 🧺 then put it in
#
# print(unique)                    # AFTER

product_ids = ["P101", "P205", "P101", "P330"]

seen = set()
duplicates = set()

for product in product_ids:
    if product  in seen:
        duplicates.add(product)
    else:
        seen.add(product)
print(duplicates)