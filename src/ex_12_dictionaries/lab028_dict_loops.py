# expected = {"status": "success", "role": "admin", "active": True}
# actual = {"status": "success", "role": "user", "active": True}
#
# for field, expected_value in expected.items():
#     actual_value = actual.get(field)
#
#     if actual_value == expected_value:
#         print(f"✅ {field}: {actual_value}")
#     else:
#         print(f"❌ {field}: expected {expected_value}, got {actual_value}")
#
# user = {"name": "Anand", "role": "QA", "city": "Hyderabad"}
#
# # A
# for key in user:
#     print(key)
#
# # B
# for value in user.values():
#     print(value)
#
# # C
# for key, value in user.items():
#     print(f"{key} = {value}")
#
# # D
# print(list(user.keys()))
#
# # E (careful!)
# for item in user.items():
#     print(item)
#
# config = {"browser": "chrome", "env": "QA", "timeout": 10}
#
# for setting, value in config.items():
#     print(f"{setting}: {value}")
#
# statuses = ["pass", "fail", "pass", "skip", "fail", "pass"]
#
# counts = {}                                   # BEFORE: empty dictionary
#
# for status in statuses:
#     counts[status] = counts.get(status, 0) + 1    # INSIDE
#
# print(counts)                                 #AFTER

word = "testing"

count = {}
for letter in word:
    count[letter] = count.get(letter, 0) + 1

print(count)

for character, count in count.items():
    print(f"{character}: {count}")
