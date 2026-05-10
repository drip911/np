# Use regex patterns to extract the usernames from the email addresses, hashtags, dates,
# and phone numbers present in a given text.

import re

text = """
Contact us at support123@gmail.com or admin@test.com
#Python #NLP #MachineLearning
Date: 12-05-2025 and 01/01/2024
Phone: 9876543210, 9123456789
"""

# Extract usernames from emails
usernames = re.findall(r'([a-zA-Z0-9._%+-]+)@', text)

# Extract hashtags
hashtags = re.findall(r'#\w+', text)

# Extract dates
dates = re.findall(r'\b\d{2}[-/]\d{2}[-/]\d{4}\b', text)

# Extract phone numbers
phones = re.findall(r'\b\d{10}\b', text)

print("Usernames:", usernames)
print("Hashtags:", hashtags)
print("Dates:", dates)
print("Phone Numbers:", phones)


# Output
# Usernames: ['support123', 'admin']
# Hashtags: ['#Python', '#NLP', '#MachineLearning']
# Dates: ['12-05-2025', '01/01/2024']
# Phone Numbers: ['9876543210', '9123456789']