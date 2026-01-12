import pandas as pd
import numpy as np
from datetime import datetime, timedelta
import random

# Set random seed for reproducibility
np.random.seed(42)
random.seed(42)

# Generate coffee shop sales data
def generate_coffee_shop_data(days=60):
    """
    Generate realistic coffee shop sales data for analysis
    """
    
    # Product inventory with costs and typical selling volumes
    products = {
        # Coffee drinks
        'Espresso': {'category': 'Coffee', 'price': 2.50, 'cost': 0.40},
        'Americano': {'category': 'Coffee', 'price': 3.00, 'cost': 0.50},
        'Latte': {'category': 'Coffee', 'price': 4.50, 'cost': 0.80},
        'Cappuccino': {'category': 'Coffee', 'price': 4.50, 'cost': 0.80},
        'Flat White': {'category': 'Coffee', 'price': 4.75, 'cost': 0.85},
        'Macchiato': {'category': 'Coffee', 'price': 4.00, 'cost': 0.70},
        'Mocha': {'category': 'Coffee', 'price': 5.00, 'cost': 1.00},
        'Cold Brew': {'category': 'Coffee', 'price': 3.75, 'cost': 0.60},
        'Iced Coffee': {'category': 'Coffee', 'price': 3.50, 'cost': 0.55},
        'Cortado': {'category': 'Coffee', 'price': 3.50, 'cost': 0.65},
        
        # Non-coffee drinks
        'Hot Chocolate': {'category': 'Hot Drinks', 'price': 4.00, 'cost': 0.75},
        'Tea': {'category': 'Hot Drinks', 'price': 2.75, 'cost': 0.30},
        'Latte Oat Milk': {'category': 'Specialty', 'price': 5.25, 'cost': 1.20},
        'Matcha Latte': {'category': 'Specialty', 'price': 5.75, 'cost': 1.30},
        
        # Pastries & Food
        'Croissant': {'category': 'Pastry', 'price': 3.50, 'cost': 1.00},
        'Pain Au Chocolat': {'category': 'Pastry', 'price': 3.75, 'cost': 1.10},
        'Banana Bread': {'category': 'Pastry', 'price': 4.00, 'cost': 1.20},
        'Blueberry Muffin': {'category': 'Pastry', 'price': 4.25, 'cost': 1.30},
        'Sourdough Toast': {'category': 'Food', 'price': 5.50, 'cost': 1.50},
        'Avocado Toast': {'category': 'Food', 'price': 7.50, 'cost': 2.50},
        'Bagel & Cream Cheese': {'category': 'Food', 'price': 5.00, 'cost': 1.40},
        'Granola Bowl': {'category': 'Food', 'price': 8.00, 'cost': 2.20},
        
        # Snacks
        'Chocolate Chip Cookie': {'category': 'Snack', 'price': 2.50, 'cost': 0.60},
        'Brownie': {'category': 'Snack', 'price': 3.50, 'cost': 0.90},
        'Energy Bar': {'category': 'Snack', 'price': 3.00, 'cost': 0.70},
        'Granola Bar': {'category': 'Snack', 'price': 2.75, 'cost': 0.65},
    }
    
    staff_members = ['John', 'Sarah', 'Mike', 'Emma', 'Alex']
    payment_methods = ['Card', 'Cash', 'Mobile Pay']
    
    records = []
    start_date = datetime(2025, 11, 1)
    
    for day_offset in range(days):
        current_date = start_date + timedelta(days=day_offset)
        day_of_week = current_date.weekday()  # 0=Monday, 6=Sunday
        
        # Fewer transactions on Sundays/Mondays, more on weekends
        if day_of_week == 6:  # Sunday
            num_transactions = np.random.randint(25, 40)
        elif day_of_week in [4, 5]:  # Friday-Saturday
            num_transactions = np.random.randint(45, 70)
        else:
            num_transactions = np.random.randint(35, 55)
        
        for trans in range(num_transactions):
            # Simulate peak hours (8-10am, 12-1pm, 3-4pm)
            hour_weights = [1, 1, 2, 3, 4, 5, 7, 9, 8, 10, 9, 8, 12, 10, 8, 7, 6, 5, 4, 2, 1, 1, 1, 1]
            hour = np.random.choice(range(24), p=np.array(hour_weights)/sum(hour_weights))
            minute = np.random.randint(0, 60)
            
            transaction_time = current_date.replace(hour=hour, minute=minute)
            
            # Number of items per transaction (1-3 items typically)
            num_items = np.random.choice([1, 2, 3], p=[0.6, 0.3, 0.1])
            
            # Select items with higher probability for popular items
            popular_items = ['Latte', 'Cappuccino', 'Americano', 'Croissant', 'Avocado Toast']
            for item_idx in range(num_items):
                if random.random() < 0.6:  # 60% chance of popular item
                    product_name = random.choice(popular_items)
                else:
                    product_name = random.choice(list(products.keys()))
                
                product_info = products[product_name]
                quantity = 1
                unit_price = product_info['price']
                cost = product_info['cost']
                
                # Apply discount occasionally (5% chance)
                discount = 0
                if random.random() < 0.05:
                    discount = round(unit_price * 0.1, 2)  # 10% discount
                
                total_sales = round((unit_price - discount) * quantity, 2)
                
                # Payment method distribution
                payment = np.random.choice(payment_methods, p=[0.5, 0.3, 0.2])
                
                # Staff on duty
                staff = random.choice(staff_members)
                
                records.append({
                    'Date': transaction_time.date(),
                    'Time': transaction_time.time(),
                    'DateTime': transaction_time,
                    'Product': product_name,
                    'Category': product_info['category'],
                    'Quantity': quantity,
                    'Unit_Price': unit_price,
                    'Discount': discount,
                    'Total_Sales': total_sales,
                    'Unit_Cost': cost,
                    'Cost': cost * quantity,
                    'Profit': total_sales - (cost * quantity),
                    'Payment_Method': payment,
                    'Staff': staff
                })
    
    df = pd.DataFrame(records)
    return df

# Generate the data
df = generate_coffee_shop_data(days=60)

# Save to CSV
df.to_csv('coffee_shop_sales.csv', index=False)
print("Coffee shop data generated successfully!")
print(f"Total records: {len(df)}")
print(f"\nFirst few records:\n{df.head()}")
print(f"\nData summary:\n{df.describe()}")
