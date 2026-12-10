"""
Mission 1 - First real API call
API: https://jsonplaceholder.typicode.com/users
Checks: status code is 200, every user has a valid email
"""
# import requests
#
# def is_valid_email(email):
#     return "@" in email and "." in email
#
# response = requests.get("https://jsonplaceholder.typicode.com/users")
#
# print(response.status_code)
#
# users = response.json()
# print(len(users))
#
# print(users[0]["name"])
#
# print(users[0]["address"]["city"])
#
# for user in users:
#     print(user["name"])
#
# print(is_valid_email("anand@test.com"))
# print(is_valid_email("anandtest.com"))
#
# valid_count = 0                                  # 1. BEFORE the loop
#
# for user in users:
#     if is_valid_email(user["email"]):            # check this user's email
#         valid_count += 1                         # 2. INSIDE: add 1
#
# print(f"Valid emails: {valid_count} of {len(users)}")   # 3. AFTER
#
# status_ok = response.status_code == 200
# all_valid = valid_count == len(users)
#
# print(f"Status OK: {status_ok}")
# print(f"All emails valid: {all_valid}")
# print(f"API test passed: {status_ok and all_valid}")