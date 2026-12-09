# # def add_print(a, b):
# #     print(a + b)          # 🗣️ shouts it
# #
# # def add_return(a, b):
# #     return a + b          # 📝 hands it back
# #
# # x = add_print(2, 3)       # shows 5 on screen... but x is None! 😮
# # y = add_return(2, 3)      # shows nothing... but y is 5! ✅
# #
# # print(x)                  # None
# # print(y * 10)             # 50
#
# # def pass_percentage(passed, total):
# #     return passed * 100 / total
# #
# #
# # result = pass_percentage(45, 50)
# # print(f"Pass %: {result}")
# #
# # assert pass_percentage(45, 50) == 90.0, "Wrong pass %"
# # assert pass_percentage(0, 10) == 0.0, "Wrong pass % for zero passes"
# # print("All checks passed ✅")
#
# def is_strong_password(password):
#     digit_count = 0
#     upper_count = 0
#
#     for character in password:
#         if character.isdigit():
#             digit_count += 1
#         elif character.isupper():
#             upper_count += 1
#
#     return len(password) >= 8 and digit_count > 0 and upper_count > 0
#
# test_data = (
#     ("Test@123", True),
#     ("test@123", False),     # no capital
#     ("Test@abc", False),     # no digit
#     ("Te@1", False),         # too short
#     ("Te@12345", True),      # exactly 8: boundary
# )
#
# all_passed = True
#
# for password, expected in test_data:
#     actual = is_strong_password(password)
#
#     if actual == expected:
#         print(f"'{password}': expected {expected}, got {actual} ✅")
#     else:
#         print(f"'{password}': expected {expected}, got {actual} ❌")
#         all_passed = False
#
# print(f"All tests passed: {all_passed}")