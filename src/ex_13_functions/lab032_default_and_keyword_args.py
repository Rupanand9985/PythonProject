# # def make_tea(sugar=1, cups):     # 💥 SyntaxError
# # def make_tea(cups, sugar=1):     # ✅
#
# # def final_price(price, quantity=1, discount_percent=0, gst_percent=18):
# #     total = price * quantity
# #     total = total - total * discount_percent / 100
# #     total = total + total * gst_percent / 100
# #     return round(total, 2)
# #
# #
# # print(final_price(1000))                                          # A
# # print(final_price(1000, 2))                         # B
# # print(final_price(1000, discount_percent=10))               # C
# # print(final_price(1000, gst_percent=0, quantity=3))         # D
#
# # def greet(name, greeting="Hello"):
# #     return f"{greeting}, {name}!"
# #
# # print(greet("Anand"))                         # A
# # print(greet("Anand", "Hi"))                   # B
# # print(greet("Anand", greeting="Welcome"))     # C
# # print(greet(greeting="Hey", name="Riya"))     # D
# # print(greet())                                # E (careful!)
# # print(greet("Anand", greting="Hi"))           # F (careful! spot the typo)
#
# def make_test_id(number, module="LOGIN", digits=3):
#     return f"TC_{module}_{number:0{digits}}"
#
#
# print(make_test_id(7))                              # TC_LOGIN_007
# print(make_test_id(7, module="CART"))               # TC_CART_007
# print(make_test_id(42, module="PAYMENT", digits=4))       # TC_PAYMENT_0042