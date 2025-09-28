from collections import Counter

# Example dictionary
text_dict = {'a': 'apple', 'b': 'banana', 'c': 'apple', 'd': 'banana', 'e': 'cherry'}

# Count the frequency of values
value_counts = Counter(text_dict.values())

print(value_counts)
# Output: Counter({'apple': 2, 'banana': 2, 'cherry': 1})
###########################################################################################
# Example dictionary
text_dict = {'a': 'apple', 'b': 'banana', 'c': 'apple', 'd': 'banana', 'e': 'cherry'}

# Initialize an empty dictionary to store frequencies
value_counts = {}

# Count the frequency of each value
for value in text_dict.values():
    value_counts[value] = value_counts.get(value, 0) + 1

print(value_counts)
# Output: {'apple': 2, 'banana': 2, 'cherry': 1}
######################################################################################
# Example dictionary
text_dict = {'a': 'apple', 'b': 'banana', 'c': 'apple', 'd': 'banana', 'e': 'cherry'}

# Count frequency using dictionary comprehension
value_counts = {value: list(text_dict.values()).count(value) for value in set(text_dict.values())}

print(value_counts)
# Output: {'apple': 2, 'banana': 2, 'cherry': 1}
