"""
Lab 018 - String Immutability and Chaining
Topic: Strings can't be changed; tools return new copies
Key points:
  -
"""
# coupon = "  save10  "
# coupon = coupon.strip()
# coupon = coupon.upper()
# print(f"'{coupon}'")

# raw_coupon = "  save10  "
# clean_coupon = raw_coupon.strip().upper()
# print(f"'{raw_coupon}' -> '{clean_coupon}'")

# print("  Hello  ".strip().upper())
# print("  Hello  ".upper().strip())

# print("Hello".lower().replace("h", "J"))
# print("Hello".replace("h", "J").lower())
#
# word = "PYTHON"
# word[0] = "J"           # ❌ TypeError (you met this in Lab 013!)
# new_word = "J" + word[1:]
# print(new_word)

# 🎯 Mini challenge: fix the buggy test
# expected = "Welcome, Anand"
# actual = "  welcome, anand  "
# actual = actual.strip()
# actual = actual.title()
# print(actual == expected)

# BUG: actual.strip() and actual.title() created cleaned copies but never stored them
# Cause: strings are immutable; string methods return a new string
# Fix: assign the result back: actual = actual.strip().title()