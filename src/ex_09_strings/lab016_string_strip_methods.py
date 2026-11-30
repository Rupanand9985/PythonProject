# ✂️ Lab 016: Strip Methods
username = "   anand_qa   "
# print(f"'{username}'")
# print(f"'{username.strip()}'")
# print(f"'{username.lstrip()}'")
# print(f"'{username.rstrip()}'")

# print(len(username))
# print(len(username.strip()))

# Strip removes new lines and tabs too:
# page_text = "\n\t  Welcome, Anand!  \n"
# print(f"'{page_text.strip()}'")

# Strip other characters:
# price = "₹499.00₹"
# print(price.strip("₹"))
# url = "https://site.com///"
# print(url.rstrip("/"))

# mini challenge

# expected_username = "anand_qa"
#
# for username in ["anand_qa", " anand_qa", "ANAND_QA ", "anand qa", "\tAnand_QA\n"]:
#
#     clean_username = username.strip().lower()
#
#     if clean_username == expected_username:
#         print(f"'{username}' -> Match ✅")
#     else:
#         print(f"'{username}' -> No match ❌")
