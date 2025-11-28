# --- Grade Calculator ---

def get_letter_grade(score):
    """Return letter grade based on score."""
    if 90 <= score <= 100:
        return "A"
    elif 80 <= score < 90:
        return "B"
    elif 70 <= score < 80:
        return "C"
    elif 60 <= score < 70:
        return "D"
    else:
        return "F"


def get_gpa(letter):
    """Return GPA value based on letter grade."""
    gpa_scale = {
        "A": 4.0,
        "B": 3.0,
        "C": 2.0,
        "D": 1.0,
        "F": 0.0
    }
    return gpa_scale.get(letter, 0.0)


print("GRADE CALCULATOR")
print("-" * 30)

scores = []
num_subjects = int(input("How many subjects? "))

# --- Input scores with validation ---
for i in range(num_subjects):
    while True:
        try:
            score = float(input(f"Enter score for subject {i+1}: "))
            if 0 <= score <= 100:
                scores.append(score)
                break
            else:
                print("❌ Invalid score! Enter a value between 0 and 100.")
        except ValueError:
            print("❌ Please enter a valid number.")

# --- Process grades ---
letter_grades = [get_letter_grade(s) for s in scores]
gpa_values = [get_gpa(l) for l in letter_grades]
overall_gpa = sum(gpa_values) / len(gpa_values)

# --- Feedback messages ---
def feedback(letter):
    if letter == "A":
        return "Excellent work! ⭐"
    elif letter == "B":
        return "Great job! Keep it up!"
    elif letter == "C":
        return "Good effort! You can still improve."
    elif letter == "D":
        return "You're passing, but try to study more."
    else:
        return "Don’t worry—keep practicing and you’ll get better!"

# --- Display results ---
print("\n" + "="*40)
print("             GRADE REPORT")
print("="*40)

for i, score in enumerate(scores):
    letter = letter_grades[i]
    print(f"Subject {i+1}: {score} → {letter} ({feedback(letter)})")

print("-"*40)
print(f"Overall GPA: {overall_gpa:.2f}")
print("="*40)


'''
What This Program Covers
1. Input Handling

Collects scores for multiple subjects

Rejects invalid or non-numeric inputs

2. Grade Assignment

Converts numerical scores → letter grades

3. Feedback Messages

Fun motivational messages based on performance.

4. GPA Calculation

Uses a standard 4.0 scale.
'''