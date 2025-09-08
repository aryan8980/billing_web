from db import get_db

db = get_db()
bills = list(db.bills.find())

print(f"Found {len(bills)} bills")
for i, bill in enumerate(bills):
    print(f"\nBill {i+1}:")
    print(f"  Keys: {list(bill.keys())}")
    
    # Check for customer info
    if 'customer' in bill:
        print(f"  Customer (lowercase): {bill['customer']}")
    elif 'Customer' in bill:
        print(f"  Customer (uppercase): {bill['Customer']}")
    else:
        print("  No customer info found!")
