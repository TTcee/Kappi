def normalize_command(text):
    return text.strip().lower()

available_commands = ["hello", "help", "version", "exit"]
commands_list = " - " + "\n - ".join(available_commands)
    
version = "0.4"
print(f"Kappi is ready\nVersion: {version}")
name = input("What is your name?\n").strip()

if name == "":
    name = "Guest"

print(f"Hello {name}!")

print("Glad to see you!\nHow can I help you?")

raw_command = input("> ")

normalized_command = normalize_command(raw_command)

if normalized_command == "hello":
    print(f"Hello {name}!")
elif normalized_command == "help":
    print(f"Available commands: \n{commands_list}")
elif normalized_command == "version":
    print(version)
elif normalized_command == "exit":
    print(f"Goodbye, {name}!")
elif normalized_command == "":
    print("Please enter a command")
else: 
    print("Unknown command")
