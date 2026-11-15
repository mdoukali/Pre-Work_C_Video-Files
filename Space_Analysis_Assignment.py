# Space Analysis

# Function A: 
#   def reverse_string(s):
#       return s[::-1]

# The space complexity for Function A would be O(n) because the same amount of memory that would be used for the input is used for the output. The same amount of characters are returned, the sequence of the characters are just inverted.

# Function B:
# def count_letters(text):
#   counts = {}
#       for char in text:
#           counts[char] = counts.get(char, 0) + 1
#       return counts

# The space complexity of Function B is O(n). For each character, counts goes up one and the dictionary holds the same amount of memory of text but creates a new dictionary.

# Function C:
# def matrix_identity(n):
#    return [[1 if i == j else 0 for j in range(n)] for i in range(n)]

# The space complexity of Function C is O(n^2). There function creates an n x n matrix. So, the higher the number, the bigger the matrix. The function is squaring n essentially every time the function runs.

# Function D:
# def running_sum(numbers):
#    total = 0
#    for num in numbers:
#        total += num
#    print(total)

# The space complexity of Function D is O(1). No matter how many numbers loop through the for loop, the total will always be one number. 

import csv
from collections import Counter

# Time complexity: O(n)
# Space complexity: O(n)

def load_emails_set(emails):

    s = set()

    with open(emails, 'r') as file:
        reader = csv.DictReader(file)
        for row in reader:
            s.add(row['email_addresses'])

    return s

# Time complexity: O(n log n)
# Space complexity: O(n)

def load_emails_list(emails):

    s = []
    count_emails = {}

    with open(emails, 'r') as file:
        reader = csv.DictReader(file)
        for row in reader:
            s.append(row['email_addresses'])

    s = sorted(s)

    for email in s:
        count_emails = Counter(s)
        if count_emails[email] >= 2:
            index = s.index(email)
            s.pop(index)
            
    return s

# On a machine with 4GB of RAM, I would prioritize memory over time and therefore use the function load_emails_list instead of load_emails_set. On a machine with 64GB of RAM, I would choose load_emails_set over load_emails_list. 64GB of RAM is plenty of RAM for what I need to accomplish, so time conplexity can be more of a focus.
