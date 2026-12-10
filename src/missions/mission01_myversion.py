# 1. Open the two built-in toolboxes (one for servers, one for JSON)

import json
import urllib.request

def is_valid_email(email):
    return "@" in email and "." in email


# 2. Store the API address in a box called url
#    https://jsonplaceholder.typicode.com/users

url = "https://jsonplaceholder.typicode.com/users"

# 3. Ask the server for the url, and from the reply get:
#    - the status code -> store it in status_code
#    - the data        -> store it in users

with urllib.request.urlopen(url) as response:
    status_code = response.status
    users = json.loads(response.read())

# 4. Print the status code and how many users came back

print(f"Status code: {status_code}")
print(f"Users received: {len(users)}")

    # 5. Write a function is_valid_email(email)
#    that RETURNS True if the email has "@" and "."

valid_count = 0
for user in users:
    if is_valid_email(user["email"]):
        valid_count += 1

# 6. Count how many users have a valid email (piggy bank!)

print(f"Valid emails: {valid_count} of {len(users)}")

# 7. Work out the verdict: status is 200 AND all emails valid. Print it.

status_ok = status_code == 200
all_valid = valid_count == len(users)

print(f"Status OK: {status_ok}")
print(f"All emails valid: {all_valid}")
print(f"API test passed: {status_ok and all_valid}")

