# ==========================================
#           TEXT ANALYZER
# ==========================================
def analyze_text(text):
    length = len(text)
    words = text.split()
    vowels = 0
    consonants = 0
    digits = 0
    uppercase = 0
    lowercase = 0
    spaces = 0
    special = 0
    frequency = {}

    for ch in text:
        frequency[ch] = frequency.get(ch, 0) + 1    # Frequency
        if ch.isdigit():
            digits += 1
        elif ch.isalpha():
            if ch.lower() in "aeiou":
                vowels += 1
            else:
                consonants += 1

            if ch.isupper():
                uppercase += 1
            else:
                lowercase += 1
        elif ch.isspace():
            spaces += 1
        else:
            special += 1

    reverse_text = text[::-1]
    clean_text = "".join(ch.lower() for ch in text if ch.isalnum())
    palindrome = "Yes" if clean_text == clean_text[::-1] else "No"
    sentence_count = 0
    for ch in text:
        if ch in ".!?":
            sentence_count += 1
    if sentence_count == 0 and words:
        sentence_count = 1
    longest = max(words, key=len) if words else ""
    shortest = min(words, key=len) if words else ""
    reading_time = round(len(words) / 200, 2)
    report = f"""
================ TEXT ANALYSIS ================
Original Text
-------------
{text}
Uppercase
---------
{text.upper()}
Lowercase
---------
{text.lower()}
Title Case
----------
{text.title()}
Character Count : {length}
Word Count      : {len(words)}
Sentence Count  : {sentence_count}
Starts With     : {text[0] if text else '-'}
Ends With       : {text[-1] if text else '-'}
Digits          : {digits}
Vowels          : {vowels}
Consonants      : {consonants}
Uppercase Count : {uppercase}
Lowercase Count : {lowercase}
Spaces          : {spaces}
Special Chars   : {special}

Reverse Text
------------
{reverse_text}
Palindrome
----------
{palindrome}
Trimmed Text
------------
{text.strip()}
Longest Word
------------
{longest}
Shortest Word
-------------
{shortest}
Estimated Reading Time
----------------------
{reading_time} minute(s)

Character Frequency
-------------------
"""
    for key, value in sorted(frequency.items()):
        report += f"{repr(key):>5} : {value}\n"

    return report
# ==============================
# Menu
# ==============================
while True:
    print("\n====== TEXT ANALYZER ======")
    print("1. Analyze Text")
    print("2. Replace Word")
    print("3. Save Report")
    print("4. Exit")
    choice = input("\nEnter choice: ")
    if choice == "1":
        text = input("\nEnter your text:\n")
        report = analyze_text(text)
        print(report)
    elif choice == "2":
        text = input("Enter Text : ")
        old = input("Replace : ")
        new = input("With : ")
        print("\nUpdated Text\n")
        print(text.replace(old, new))
    elif choice == "3":
        text = input("Enter Text : ")
        report = analyze_text(text)
        filename = input("File name (without extension): ")
        with open(filename + ".txt", "w", encoding="utf-8") as file:
            file.write(report)
        print("\nReport saved successfully!")
    elif choice == "4":
        print("\nThank you for using Text Analyzer!")
        break
    else:
        print("Invalid Choice!")