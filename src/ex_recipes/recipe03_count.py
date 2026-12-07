# count = 0                  # 1. BEFORE the loop: empty piggy bank
# for item in items:         # REPEAT: for each item
#     if <it matches>:       # DECIDE: should I count this one?
#         count += 1         # 2. INSIDE: drop a coin in
# print(count)               # 3. AFTER the loop: open it

# password = "Test@2026!"
#
# letters = 0          # 3 piggy banks, BEFORE the loop
# digits = 0
# special = 0

# for character in password:
#     if character.isalpha():
#         letters += 1
#     elif character.isdigit():
#         digits += 1
#     else:
#         special += 1
#
# print(f"Letters: {letters}")
# print(f"Digits: {digits}")
# print(f"Special: {special}")


# pages = ["Home", "Search", "Cart", "Checkout"]
# load_times = [1.2, 3.8, 0.9, 2.6]
#
# slow_pages = []                              # 1. empty basket BEFORE
#
# for page, time in zip(pages, load_times):    # repeat
#     if time > 2.5:                           # decide
#         slow_pages.append(page)              # 2. put it in INSIDE
#
# print(f"Slow pages: {slow_pages}")           # 3. use it AFTER
# print(f"Count: {len(slow_pages)}")

# A: filter
# prices = [99, 650, 1200, 300]
# expensive = []
# for p in prices:
#     if p > 500:
#         expensive.append(p)
# print(expensive)
#
# # B: transform (no if!)
# names = ["chrome", "firefox"]
# upper_names = []
# for n in names:
#     upper_names.append(n.upper())
# print(upper_names)
#
# # C: basket in the wrong place
# for p in [99, 650, 1200]:
#     big = []
#     if p > 500:
#         big.append(p)
# print(big)

# tests = ["TC_101", "TC_102", "TC_103", "TC_104"]
# statuses = ["pass", "fail", "pass", "fail"]
#
# failed_tests = []
#
# for test, status in zip(tests, statuses):
#     if status == "fail":
#         failed_tests.append(test)
#
# print(f"Failed: {failed_tests}")
#
# page_prices = ["₹1,299", "₹499", "₹2,150", "₹99"]
#
# clean_prices = []
# for price in page_prices:
#     number = int(price.replace("₹", "").replace(",", ""))
#     clean_prices.append(number)
#
# print(clean_prices)
# print(f"Total: ₹{sum(clean_prices)}")
#
# links = ["/home", "/about", "/careers", "/blog", "/contact"]
# status_codes = [200, 404, 200, 500, 200]
#
# broken_links = []
# for link, code in zip(links,status_codes):
#     if code != 200:
#         broken_links.append(link)
# print(f"Broken links: {broken_links}")
# print(f"Broken: {len(broken_links)}/ {len(links)}")

tests = ["TC_101", "TC_102", "TC_103", "TC_104", "TC_105", "TC_106"]
statuses = ["pass", "fail", "pass", "skip", "fail", "pass"]
times = [2.1, 5.4, 1.8, 0.0, 3.2, 2.5]

passed = 0
failed = 0
skipped = 0
total_time = 0
failed_tests = []

print("=== Nightly Test Report ===")
for test, status, time in zip(tests, statuses, times):
    print(f"{test}: {status} ({time}s)")
    total_time += time

    if status == "pass":
        passed += 1
    elif status == "fail":
        failed += 1
        failed_tests.append(test)
    else:
        skipped += 1

pass_percent = passed * 100 / len(tests)

if pass_percent > 80:
    decision = "Ready"
else:
    decision = "Blocked"

print("---")
print(f"Passed: {passed} | Failed: {failed} | Skipped: {skipped}")
print(f"Failed testes: {failed_tests}")
print(f"Total time: {total_time}s")
print(f"Pass %: {pass_percent}%")
print(f"Release decision: {decision}")
