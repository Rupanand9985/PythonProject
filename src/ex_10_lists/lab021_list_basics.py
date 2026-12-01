# 📋 Lab 021: List Basics
# browsers = ["Chrome", "Firefox", "Edge"]
# response_times = [1.2, 0.8, 2.5, 1.9]
# test_data = ["TC_101", 200, True]
# empty_list = []
#
# print(browsers)
# print(type(browsers))
# print(len(response_times))
# print(len(empty_list))

# Indexing and slicing (same as strings!)
modules = ["Login", "Search", "Cart", "Payment", "Logout"]
# print(modules[0])
# print(modules[-1])
# print(modules[1:4])
# print(modules[:2])
# print(modules[::-1])
# print(modules[10])    #🔨 Break it
# modules[2] = "Checkout"  #changing an item
# print(modules)

# Comparing lists
# expected_menu = ["Home", "Products", "Cart"]
# actual_menu = ["Home", "Products", "Cart"]
# print(expected_menu == actual_menu)
#
# actual_menu_2 = ["Home", "Cart", "Products"]
# print(expected_menu == actual_menu_2)    # 🤔 guess!

# Quick tools
# response_times = [1.2, 0.8, 2.5, 1.9]
# print(max(response_times))
# print(min(response_times))
# print(sum(response_times))
# print(sum(response_times) / len(response_times))

# 🎯 Mini challenge: API performance report
response_times = [1.2, 0.8, 2.5, 1.9, 3.1, 0.9]
fastest_response = min(response_times)
slowest_response = max(response_times)
total_requests = len(response_times)
average = sum(response_times)/total_requests

print(f"Fastest: {fastest_response}s")
print(f"Slowest: {slowest_response}s")
print(f"Average: {average:.2f}s")
print(f"Total requests: {total_requests}")

assert slowest_response < 3, f"Too slow! Slowest response was {slowest_response}s"
print("Performance check passed ✅")