# # response = {
# #     "id": 101,
# #     "name": "Anand",
# #     "email": "anand@test.com",
# #     "role": "tester"
# # }
# #
# # # 1. Read a value by its key
# # print(response["name"])
# # print(response["email"])
# #
# # # 2. Check a value (a real API test!)
# # if response["role"] == "tester":
# #     print("Role is correct ✅")
# #
# # # 3. Change a value
# # response["role"] = "senior tester"
# #
# # # 4. Add a new pair
# # response["city"] = "Hyderabad"
# #
# # print(response)
# # print(len(response))
#
# # product = {"name": "Mouse", "price": 499, "in_stock": True}
# #
# # print(product["price"])                 # A
# # print(product["price"] * 2)             # B
# # print("name" in product)                # C
# # print("Mouse" in product)               # D (careful!)
# # print(product.get("color"))             # E
# # print(product.get("color", "N/A"))      # F
# # # print(product["color"])                 # G (careful!)
# #
# # test_case = {
# #     "id": "TC_101",
# #     "title": "Login with valid user",
# #     "priority": "High",
# #     "status": "Not run"
# # }
#
# # print(f"Running {test_case["id"]}: {test_case["title"]}")
# #
# # test_case["status"] = "Passed"          # mark it as "Passed"
# #
# # test_case["tester"] = "Anand"     # add your name
# #
# # print(test_case)
#
# # print(f"Running {test_case['id']}: {test_case['title']}")
# # test_case["status"] = "Passed"
# # test_case["tester"] = "Anand"
# # print(test_case)
#
# response = {
#     "status_code": 200,
#     "user": "anand_qa",
#     "role": "admin",
#     "response_time": 1.8
# }
#
# role_ok = response["role"] == "admin"
# fast_ok = response["response_time"] <= 2
# status_ok = response["status_code"] == 200
#
# has_token = "token" in response
#
# print(f"Status 200: {status_ok}")
# print(f"Role admin: {role_ok}")
# print(f"Fast enough: {fast_ok}")
# print(f"Has token: {has_token}")
# print(f"API test passed: {status_ok and role_ok and fast_ok and has_token}")

