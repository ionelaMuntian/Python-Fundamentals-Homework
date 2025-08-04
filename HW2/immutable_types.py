a = 10
print(f"Original a: {a}, id: {id(a)}")

a += 5
print(f"Modified a: {a}, id: {id(a)}")  # new id = new object

b = 3.14
print(f"Original b: {b}, id: {id(b)}")

b *= 2
print(f"Modified b: {b}, id: {id(b)}")  # new id = new object
