# response = {
#     "status": "success",
#     "data": {                          # 🪆 a dictionary inside
#         "user": {                      # 🪆🪆 another one inside that
#             "name": "Anand",
#             "email": "anand@test.com"
#         },
#         "roles": ["tester", "admin"]   # 📋 a list inside
#     }
# }
#
#
# response = {
#     "status": "success",
#     "data": {
#         "user": {"name": "Anand", "city": "Hyderabad"},
#         "roles": ["tester", "admin"]
#     }
# }
#
# print(response["status"])                     # A
# print(response["data"]["user"]["city"])       # B
# print(response["data"]["roles"])              # C
# print(response["data"]["roles"][0])           # D
# print(len(response["data"]["roles"]))         # E
# print("admin" in response["data"]["roles"])   # F
# print(response["data"]["name"])               # G (careful!)
#
# response = {
#     "status_code": 200,
#     "body": {
#         "user": {"id": 101, "username": "anand_qa"},
#         "token": "abc123xyz"
#     }
# }
#
# username = response["body"]["user"]["username"]
# token = response["body"]["token"]
#
# print(f"Logged in as {username}")
# print(f"Token received: {token}")

# users = [
#     {"name": "Anand", "email": "anand@test.com", "active": True},
#     {"name": "Riya", "email": "", "active": True},
#     {"name": "Kiran", "email": "kiran@test.com", "active": False},
# ]
#
# active_users = 0
# missing_email = []
#
# for user in users:
#     if user["active"]:
#         active_users += 1
#     if user["email"] == "":
#         missing_email.append(user["name"])
#
#
# print(f"Active users: {active_users}")
# print(f"Missing emails: {missing_email}")

response = {
    "status_code": 200,
    "customer": {"id": 7, "name": "Anand"},
    "orders": [
        {"order_id": "ORD-1", "amount": 1299, "status": "delivered"},
        {"order_id": "ORD-2", "amount": 499, "status": "cancelled"},
        {"order_id": "ORD-3", "amount": 2150, "status": "delivered"},
        {"order_id": "ORD-4", "amount": 99, "status": "pending"},
    ]
}

customer_name = (response["customer"]["name"])
orders = response["orders"]
delivered_total = 0
status_count = {}
biggest_id = orders[0]["order_id"]
biggest_amount = orders[0]["amount"]

print(f"Customer: {customer_name}")
print(f"orders: {len(orders)}")

for order in orders:
    print(order["order_id"], order["amount"], order["status"])


for order in orders:
    if order["status"] == "delivered":
        delivered_total += order["amount"]

    status = order["status"]
    status_count[status] = status_count.get(status, 0) + 1

    if order["amount"] > biggest_amount:
       biggest_amount = order["amount"]
       biggest_id = order["order_id"]