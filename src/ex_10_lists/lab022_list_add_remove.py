"""
Lab 022 - Adding and Removing List Items
Topic: Growing and shrinking a list
Key points:
  -
"""

# results = []
# results.append("pass")
# results.append("fail")
# results.append("pass")
# print(results)
# print(len(results))

# .insert() and .extend()

# browsers = ["Chrome", "Edge"]
# browsers.insert(1, "Firefox")
# print(browsers)
#
# browsers.extend(["Safari", "Opera"])
# print(browsers)

# append vs extend
# a = ["Chrome"]
# a.append(["Brave", "Vivaldi"])
# print(a)
#
# b = ["Chrome"]
# b.extend(["Brave", "Vivaldi"])
# print

# .remove() and .pop()
# bugs = ["BUG-1", "BUG-2", "BUG-3", "BUG-4"]
#
# bugs.remove("BUG-2")
# print(bugs)
#
# last_bug = bugs.pop()
# print(f"Closed: {last_bug}")
# print(bugs)
#
# first_bug = bugs.pop(0)
# print(f"Closed: {first_bug}")
# print(bugs)

# Safe remove (tester thinking 🧠)
# bugs = ["BUG-1", "BUG-3"]
# bug_to_close = "BUG-99"
#
# if bug_to_close in bugs:
#     bugs.remove(bug_to_close)
#     print(f"{bug_to_close} closed ✅")
# else:
#     print(f"{bug_to_close} not found ⚠️")

# The None trap ⚠️
# results = ["pass"]
# results = results.append("fail")
# print(results)

# 🎯 Mini challenge: Collect test results

# test_cases = ["TC_101", "TC_102", "TC_103", "TC_104", "TC_105"]
# statuses = ["pass", "fail", "pass", "pass", "fail"]
# passed_tests = []
# failed_tests = []
# for i in range(len(test_cases)):
#     if statuses[i] == "pass":
#         passed_tests.append(test_cases[i])
#     else:
#         failed_tests.append(test_cases[i])
# pass_percent = len(passed_tests) * 100 / len(test_cases)
#
# print(f"Passed: {passed_tests}")
# print(f"Failed: {failed_tests}")
# print(f"Pass Percent: {pass_percent}")
