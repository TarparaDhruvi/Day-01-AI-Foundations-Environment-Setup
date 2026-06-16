# contact_book.py
# Day 04 Mini Project — Contact Book
# Uses tuples, dictionaries, and sets together

contacts = {}
all_tags = set()

def add_contact(name, phone, email, tags):
    """Add a new contact."""
    contacts[name] = {
        "phone" : phone,
        "email" : email,
        "tags"  : set(tags),
        "info"  : (name, phone, email)
    }

    all_tags.update(tags)
    print(f"  ✅ Added: {name}")

def search_contact(name):
    """Search my name (partial match)"""
    results = {k: v for k, v in contacts.items() if name.lower() in k.lower()}
    if results:
        for cname, info in results.items():
            print(f"  📞 {cname}: {info['phone']} | {info['email']} | Tags: {info['tags']}")
    else:
        print(f"  ❌ No contact found for '{name}'")

def search_by_tag(tag):
    """Find all contact with a given tag."""
    matches = [name for name, info in contacts.items() if tag in info["tags"]]
    print(f" Contact tagged '{tag}': {matches}")

def display_all():
    """Display all contact in a formatted table."""
    print("\n" + "=" * 65)
    print(f"{'Name':<15}  {'Phone':<15}  {'Email':<15}  {'tags'}")
    print("-" * 65)
     
    for name, info in sorted(contacts.items()):
        tags_str = ", ".join(sorted(info["tags"]))
        print(f"  {name:<15} {info['phone']:<15} {info['email']:<25} {tags_str}")
    print("=" * 65)
    print(f"  Total contacts: {len(contacts)} | Unique tags: {all_tags}")
    print("=" * 65)


# Sample data
print("\n🔵 Adding contacts...")
add_contact("Arjun Sharma",  "+91-9876543210", "arjun@gmail.com",  ["friend", "college", "python"])
add_contact("Priya Patel",   "+91-9123456789", "priya@outlook.com", ["work",   "colleague"])
add_contact("Rahul Verma",   "+91-9988776655", "rahul@yahoo.com",  ["friend", "college"])
add_contact("Sneha Reddy",   "+91-9871234567", "sneha@gmail.com",  ["work",   "mentor",   "python"])
add_contact("Vikram Singh",  "+91-9001122334", "vikram@gmail.com", ["friend", "gym"])     

print("\n📋 All Contacts:")
display_all()

print("\n🔍 Search for 'arjun':")
search_contact("arjun")

print("\n🏷️  Search by tag 'python':")  
search_by_tag("python")

print("\n🏷️  Search by tag 'work':")
search_by_tag("work")