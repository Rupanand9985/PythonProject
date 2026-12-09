def add_print(a, b):
    print(a + b)          # 🗣️ shouts it

def add_return(a, b):
    return a + b          # 📝 hands it back

x = add_print(2, 3)       # shows 5 on screen... but x is None! 😮
y = add_return(2, 3)      # shows nothing... but y is 5! ✅

print(x)                  # None
print(y * 10)             # 50