# load_times = [1.2, 3.8, 0.9, 2.6]
#
# slowest = load_times[0]          # 1. BEFORE: the first one is "best so far"
#
# for time in load_times:          # repeat
#     if time > slowest:           # decide: is this one bigger?
#         slowest = time           # 2. INSIDE: replace the best so far
#
# print(f"Slowest: {slowest}s")    # 3. AFTER

# results = ["pass", "pass", "fail", "pass", "pass"]
#
# found_fail = False                  # 1. BEFORE: assume not found
#
# for result in results:
#     if result == "fail":
#         found_fail = True           # 2. INSIDE: found it!
#         break                       # stop, no need to check the rest
# if found_fail:                      # 3. AFTER: report
#       print("At least one test failed ❌")
# else:
#       print("All tests passed ✅")

# A
# scores = [45, 82, 67, 91, 30]
# best = scores[0]
# for s in scores:
#     if s > best:
#         best = s
# print(best)
#
# # B: smallest
# lowest = scores[0]
# for s in scores:
#     if s < lowest:
#         lowest = s
# print(lowest)
#
# # C: the trap!
# lowest = 0
# for s in scores:
#     if s < lowest:
#         lowest = s
# print(lowest)
#
# # D: break
# for name in ["Asha", "Ravi", "Riya", "Kiran"]:
#     print(f"Checking {name}")
#     if name == "Riya":
#         print("Found Riya!")
#         break

# prices = [499, 1299, 249, 899, 349]
#
# cheapest = prices[0]
#
# for price in prices:
#     if price < cheapest:
#         cheapest = price
#
# print(f"Cheapest: ₹{cheapest}")

# pages = ["Home", "Search", "Cart", "Checkout"]
# load_times = [1.2, 3.8, 0.9, 2.6]
#
# slowest_time = load_times[0]
# slowest_page = pages[0]
#
# for page, time in zip(pages, load_times):
#     if time > slowest_time:
#         slowest_time = time
#         slowest_page = page
# print(f"Slowest page: {slowest_page} ({slowest_time}s)")

# numbers = [42, 7, 93, 18, 56]
#
# largest = numbers[0]
# smallest = numbers[0]
#
# for number in numbers:
#     if number > largest:
#         largest = number
#     elif number < smallest:
#         smallest = number
#
# print(f"Largest: {largest}")
# print(f"Smallest: {smallest}")

tests = ["TC_101", "TC_102", "TC_103", "TC_104"]
statuses = ["pass", "pass", "fail", "fail"]

first_failure = ""

for test, status in zip(tests, statuses):
    if status == "fail":
        first_failure = test
        break

if first_failure == "":                 # AFTER: found or not?
    print("No failures ✅")
else:
    print(f"First failure: {first_failure}")
