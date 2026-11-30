"""
Lab 020 - Looping Over a String
Topic: Visiting each character and checking it
Key points:
  -
"""

# for character in "Test@1":
#     print(character)

# for character in "Test@1":
#     print(f"{character} -> digit: {character.isdigit()}, capital: {character.isupper()}")

# password = "Test@123"
# digit_count = 0
#
# for character in password:
#     if character.isdigit():
#         digit_count += 1
#
# print(f"Digits: {digit_count}")
#
# password = "Test@123"
# digit_count = 0
# upper_count = 0
# special_count = 0

# for character in password:
#     if character.isdigit():
#         digit_count += 1
#     elif character.isupper():
#         upper_count += 1
#     elif character in "!@#$%^&*":
#         special_count += 1
#
# print(f"Digits: {digit_count}, Capitals: {upper_count}, Special: {special_count}")

# Whole-string shortcuts

# print("9876543210".isdigit())     # 🤔
# print("98765 43210".isdigit())    # 🤔 (space in the middle!)
# print("Anand".isalpha())          # 🤔
# print("Anand Kumar".isalpha())    # 🤔 (space!)
# print("".isdigit())               # 🤔 empty string?

# 💼 QA use: a mobile number field check in one line:
# mobile = "9876543210"
# print(mobile.isdigit() and len(mobile) == 10)

# 🎯 Mini challenge: Password Strength Checker 💪

# password = input("Enter your password: ")
#
# digit_count = 0
# upper_count = 0
# Special_count = 0
#
# for character in password:
#     if character.isdigit():
#         digit_count += 1
#     elif character.isupper():
#         upper_count += 1
#     elif character in "!@#$%^&*":
#         Special_count += 1
#
# length_ok = len(password) >= 8
# has_digit = digit_count > 0
# has_upper = upper_count > 0
# has_special = Special_count > 0
#
# print(f"Lentgth OK: {length_ok}")
# print(f"Has Digit: {has_digit}")
# print(f"Has Capital: {has_upper}")
# print(f"Has Special: {has_special}")
#
# if length_ok and digit_count and upper_count and Special_count:
#     print(f"Strong Password")
# else:
#     print(f"weak Password")

# # Interview program: count vowels
#
# sentence = input("Enter a sentence: ")
# sentence = sentence.lower()
# vowel_count = 0
#
# for character in sentence:
#     if character in 'aeiou':
#         vowel_count += 1
# print(f"vowel count: {vowel_count}")






