"""
Lab 014 - String Slicing
Topic: Cutting a piece out of a string
Key points:
  -
"""

# test_id = "TC_LOGIN_007"
# print(test_id[0:2])
# print(test_id[3:8])
# print(test_id[9:12])

# print(test_id[:2])     # from the start
# print(test_id[9:])     # to the end
# print(test_id[:])      # the whole string

# print(test_id[-3:])    # last 3
# print(test_id[:-4])    # everything except the last 4

# word = "PYTHON"
# # print(word[::2])     # every 2nd character
# # print(word[::-1])    # backwards!
#
# print(word[2:100])
# print(word[50:60])

# 🧩 Challenge 1: Order ID Breakdown

# Challenge 1: Order ID breakdown
# order_id = "ORD-2026-11-00457"
#
# print(f"Prefix: {order_id[0:3]}")
# print(f"Year: {order_id[4:8]}")
# print(f"Month: {order_id[9:11]}")
# print(f"Number: {order_id[12:]}")

# Challenge 2: Mask a card number
# card = "4111222233334444"
#
# last_four = card[-4:]
# star_count = len(card) - 4
# masked_card = "*" * star_count + last_four
#
# print(masked_card)

# Challenge 3: Palindrome check
# word = input("Enter a word: ")
# reversed_word = word[::-1]
#
# if word == reversed_word:
#     print("Palindrome ✅")
# else:
#     print("Not a palindrome ❌")