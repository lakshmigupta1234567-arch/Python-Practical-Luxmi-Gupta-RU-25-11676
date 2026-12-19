
# Name: Luxmi Gupta
# Roll Number: RU-25-11676
# Unit: 1
# Question Number: 1.2

print("TEXT FORENSICS AND PASSWORD AUDITOR")

text = input("Enter a paragraph: ")
password = input("Enter a password: ")

# Word and sentence count
words = text.split()

sentences = [
    s for s in text.replace("!", ".").replace("?", ".").split(".")
    if s.strip()
]

print("\n--- TEXT ANALYSIS ---")

print("Total Words:", len(words))
print("Total Sentences:", len(sentences))

# Character breakdown
upper = sum(c.isupper() for c in text)
lower = sum(c.islower() for c in text)
digits = sum(c.isdigit() for c in text)
spaces = sum(c.isspace() for c in text)
special = sum(not c.isalnum() and not c.isspace() for c in text)

print("Uppercase:", upper)
print("Lowercase:", lower)
print("Digits:", digits)
print("Special Symbols:", special)
print("Spaces:", spaces)

# Palindrome words
palindrome = []

for word in words:
    clean = word.strip(".,!?;:")

    if len(clean) > 1 and clean.lower() == clean[::-1].lower():
        palindrome.append(clean)

print("Palindrome Words:", palindrome)

# Reverse words
reversed_words = [word[::-1] for word in words]
print("Reversed Words:", reversed_words)

# Masked preview
masked = []

for word in words:
    if len(word) > 2:
        masked.append(word[0] + "*" * (len(word)-2) + word[-1])
    else:
        masked.append("*" * len(word))

print("Masked Preview:", " ".join(masked))

# Email and phone masking
for word in words:
    if "@" in word and "." in word:
        print("Masked Email:", word[:2] + "***" + word[word.find("@"):])

    elif word.isdigit() and len(word) == 10:
        print("Masked Phone:", "******" + word[-4:])

# Password security rules
print("\n--- PASSWORD SECURITY ---")

rules = [
    len(password) >= 10,
    any(c.isupper() for c in password) and
    any(c.islower() for c in password),
    any(c.isdigit() for c in password),
    any(not c.isalnum() and not c.isspace() for c in password),
    not any(c.isspace() for c in password)
]

labels = [
    "Minimum 10 Characters",
    "Mixed Uppercase and Lowercase",
    "Contains Digit",
    "Contains Special Symbol",
    "No Spaces"
]

score = 0

for label, result in zip(labels, rules):
    if result:
        print(label, ": Passed")
        score += 1
    else:
        print(label, ": Failed")

print("\nPassword Strength:", score, "/ 5")
