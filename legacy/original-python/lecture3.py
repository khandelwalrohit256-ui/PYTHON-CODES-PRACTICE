string = input("Enter a string: ")

vowels = "aeiouAEIOU"
vowel_count = 0
consonant_count = 0

for char in string:
    if char.isalpha():
        if char in vowels:
            vowel_count += 1
        else:
            consonant_count += 1

reverse_string = string[::-1]

clean_string = string.replace(" ", "").lower()

if clean_string == clean_string[::-1]:
    palindrome_result = "Palindrome"
else:
    palindrome_result = "Not a palindrome"

words = string.lower().split()
word_frequency = {}

for word in words:
    if word in word_frequency:
        word_frequency[word] += 1
    else:
        word_frequency[word] = 1

print("Number of vowels:", vowel_count)
print("Number of consonants:", consonant_count)
print("Reverse string:", reverse_string)
print("Palindrome check:", palindrome_result)

print("Word frequency:")
for word, count in word_frequency.items():
    print(word, ":", count)
