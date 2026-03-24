import os

print("Current working directory:")
print(os.getcwd())
print("\n")

print("Searching for ALL .xlsx files inside project...\n")

for root, dirs, files in os.walk(os.getcwd()):
    for file in files:
        if file.endswith(".xlsx"):
            print(os.path.join(root, file))
