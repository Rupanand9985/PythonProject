# browsers = ["Chrome", "Firefox", "Edge"]
#
# for browser in browsers:
#     print(f"Testing on {browser}...")
#
# print("All browsers done ✅")

# for i in range(3):
#     print(i)

# for i in range(1, 4):
#     print(f"TC_{i}")

# for letter in "QA":
#     print(letter)

# for test in ["login", "search"]:
#     print(f"Running {test}")
# print("Done")
#
# for test in ["login", "search"]:
#     print(f"Running {test}")
# print("Done")


# steps = ["Open browser", "Enter username", "Enter password", "Click login"]
#
# number = 1
#
# for step in steps:
#     print(f"Step {number}: {step}")
#     number += 1
#
# print(f"Total steps: {len(steps)}")

# Step 6: Test data generator
# 1. Plain English: for each number from 1 to 5, print an email
#    made of "user", the number with 2 digits, and "@test.com".
# 2. Shape: for + range, because we repeat a known number of times (5).
# 3. :02 pads the number to 2 digits (1 -> 01).

# for i in range(1, 6):
#     print(f"user{i:02}@test.com")

# emails = []
#
# for i in range(1,6):
#     emails.append(f"user{i:02}@creo.com")
#
# print (emails)
# print (f"Created: {len(emails)} test users")

# Real-life task: page load checker ⚡
# pages = ["Home", "Search", "Cart", "Checkout"]
# load_times = [1.2, 3.8, 0.9, 2.6]
#
# for page, time in zip(pages, load_times):
#     if time <= 2.5:
#         print(f"{page}: {time}s is OK")
#     else:
#         print(f"{page}: {time}s too slow")

# A: counter in the wrong place
# for result in ["pass", "fail", "fail"]:
#     count = 0
#     if result == "fail":
#         count += 1
# print(count)
#
# # B: print in the wrong place
# count = 0
# for result in ["pass", "fail", "fail"]:
#     if result == "fail":
#         count += 1
#     print(count)
#
# # C: a total, not a counter
# total = 0
# for price in [100, 250, 50]:
#     total += price
# print(total)

# test_times = [12, 8, 15, 5, 20]    # seconds per test
#
# total_time = 0
#
# for t in test_times:
#     total_time += t
#
# print(f"Total time: {total_time} seconds")

score = int(input("Enter your score: "))

if score >= 90:
    print("Grade: A")
elif score >= 80:
    print("Grade: B")
elif score >= 70:
    print("Grade: C")
elif score >= 60:
    print("Grade: D")
else:
    print("Grade: F")