from datetime import datetime

# --- Collecting user input ---
name = input("Enter your name: ")              # string
age = int(input("Enter your age: "))           # integer
city = input("Enter your city: ")              # string
profession = input("Enter your profession: ")  # string

# --- Processing data ---
current_year = datetime.now().year
birth_year = current_year - age

# Using a dictionary (another data type)
info = {
    "Name": name,
    "Age": age,
    "City": city,
    "Profession": profession,
    "Birth Year": birth_year
}

# --- Display formatted information card ---
print("\n" + "="*40)
print("      PERSONAL INFORMATION CARD")
print("="*40)

for key, value in info.items():
    print(f"{key:<12}: {value}")

print("="*40)
