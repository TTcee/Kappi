version ="0.2"
print(f"Kappi is ready\nVersion: {version}")
name = input("What is your name?\n").strip()

if name == "":
    name = "Guest"

print(f"Hello {name}!")

print("Glad to see you!\nHow can I help you?")