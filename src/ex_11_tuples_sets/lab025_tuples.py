# screen_sizes = (
#     ("Mobile", 375, 812),
#     ("Tablet", 768, 1024),
#     ("Desktop", 1920, 1080),
# )
#
# for name, width, height in screen_sizes:
#     print(f"Testing on {name}: {width} x {height}")
#
# device = ("Mobile", 375, 812)
# name, width, height = device       # 3 boxes, 3 values
# print(name)       # Mobile
#
# size = (1920, 1080)
#
# print(size[0])             # A
# print(len(size))           # B
# print(type(size))          # C
#
# width, height = size
# print(height)              # D
#
# print(1080 in size)        # E
#
# # size[0] = 1366             # F (careful!)
#
# login_data = (
#     ("admin", "Admin@123"),
#     ("guest", "Guest@456"),
# )
#
# for user, password in login_data:
#     print(f"Logging in as {user} with password {password}")
#
# a = ("Chrome")    #the brackets are just grouping, like in maths (2 + 3)
# b = ("Chrome",)   #the comma makes it a tuple!
# print(type(a))
# print(type(b))

correct_password = "Test@123"

test_data = (
    ("TC_01", "Test@123", "pass"),
    ("TC_02", "test@123", "fail"),
    ("TC_03", "", "fail"),
    ("TC_04", "Test@123 ", "fail"),
)

all_matched = True

for username, password, result in test_data:
    if password == correct_password:
        actual = "pass"
    else:
        actual = "fail"

    if actual == result:
        print(f"{username}: expected {result}, got{actual}")
    else:
        print(f"{username}: expected {result}, got{actual} ❌")
        all_matched = False  # lower the flag

print(f"All tests matched: {all_matched}")
