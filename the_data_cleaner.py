import re

records = [
    "Name: Alice Johnson | Email: alice.j@gmail.com | Phone: (555) 123-4567 | Joined: 01/15/2023",
    "Name: Bob Smith | Email: bob_smith@yahoo.com | Phone: 555.987.6543 | Joined: 03-22-2023",
    "Name: Charlie Brown | Email: charlie@outlook.com | Phone: 555 111 2222 | Joined: 2023/07/01",
    "Name: Diana Prince | Email: diana.prince@company.co.uk | Phone: (555)444-3333 | Joined: 11/30/2023",
]

print("=" * 40)
print("          Record Information      ")
print("=" * 40)

def extract_names(records):

    # Print first and last name of each person (using a list comprehension)
    pattern = r'(\:([A-Za-z\s]+)\|)'
    match = [re.search(pattern, record).group(2).strip() for record in records]

    print(f"\nNames: {match}\n")

def extract_emails(records):

    # Print each person's email address (using a list comprehension)
    pattern = r'[\w.+-]+@[\w-]+\.[\w.]+'
    match = [re.search(pattern, record).group() for record in records]
    
    print(f"Email addresses: {match}\n")

pattern = r'\(?(\d{3})\)?[-.\s]?(\d{3})[-.\s]?(\d{4})'

def normalize_phone(records):

    print("Phone numbers:\n")
    for record in records:
        clean = re.sub(pattern, r'\1-\2-\3', record)
        match = re.search(r'(\d{3}-\d{3}-\d{4})', clean).group()
        print(match)

def extract_dates(records):

    pattern = r'(\d+[-\/]\d+[-\/]\d+)'
    match = [re.search(pattern, record).group() for record in records]
    print(f"\nDates: {match}")

extract_names(records)
extract_emails(records)
normalize_phone(records)
extract_dates(records)
