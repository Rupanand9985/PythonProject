"""
Lab 019 - Split and Join
Topic: Breaking text into a list, and gluing a list into text
Key points:
  -
"""

# Split on a separator
# log_line = "TC_101,Login,Passed,2.5"
# parts = log_line.split(",")
# print(parts)
# print(type(parts))
# print(len(parts))
#
# print(parts[0])     # 🤔 guess
# print(parts[2])     # 🤔 guess
# print(parts[-1])    # 🤔 guess (last piece!)
#
# print(parts[3] + 1)

# sentence = "Login   test passed   successfully"
# words = sentence.split()
# print(words)
# print(len(words))
# print(sentence.split(" "))

# Join
# browsers = ["Chrome", "Firefox", "Edge"]
# print(" | ".join(browsers))
# print("-".join(browsers))
# print(", ".join(browsers))

# print("-".join(["TC", 101]))    # 🔨 TypeError! 101 is a number

# messy = "  Login    test   passed  "
# clean = " ".join(messy.split())
# print(f"'{clean}'")

# 🎯 Mini challenge 1: Test ID parser
# test_id = "TC_LOGIN_007"
#
# separate_ids = test_id.split("_")
# print(separate_ids)
# user = "TC"
# module = separate_ids[1]
# number = int(separate_ids[2])
#
# print(f"module : {module}")
# print(f"number : {number}")

# 🎯 Mini challenge 2: Count words (interview program! 🎯)
# sentence = input("Enter a sentence: ")
# words = sentence.split()
# print(f"word_count: {len(words)}")
