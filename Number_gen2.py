import random
import os
import csv
from datetime import datetime

class MultiCountryPhoneGenerator:
    def __init__(self):
        self.country_data = {
            '1': {
                'name': 'Pakistan',
                'country_code': '92',
                'locations': [
                    {'city': 'Karachi', 'prefix': '300'},
                    {'city': 'Lahore', 'prefix': '301'},
                    {'city': 'Islamabad', 'prefix': '302'},
                    {'city': 'Rawalpindi', 'prefix': '303'},
                    {'city': 'Peshawar', 'prefix': '304'}
                ],
                'generate': self.generate_pakistan
            },
            '2': {
                'name': 'India',
                'country_code': '91',
                'locations': [
                    {'city': 'Delhi', 'prefix': '98'},
                    {'city': 'Mumbai', 'prefix': '22'},
                    {'city': 'Bangalore', 'prefix': '80'},
                    {'city': 'Hyderabad', 'prefix': '40'},
                    {'city': 'Chennai', 'prefix': '44'}
                ],
                'generate': self.generate_india
            },
            '3': {
                'name': 'Bangladesh',
                'country_code': '880',
                'locations': [
                    {'city': 'Dhaka', 'prefix': '01'},
                    {'city': 'Chittagong', 'prefix': '02'},
                    {'city': 'Khulna', 'prefix': '031'},
                    {'city': 'Sylhet', 'prefix': '081'},
                    {'city': 'Barishal', 'prefix': '041'}
                ],
                'generate': self.generate_bangladesh
            },
            '4': {
                'name': 'USA',
                'country_code': '1',
                'locations': [
                    {'city': 'New York', 'area_code': '212'},
                    {'city': 'Los Angeles', 'area_code': '213'},
                    {'city': 'Chicago', 'area_code': '312'},
                    {'city': 'Houston', 'area_code': '713'},
                    {'city': 'Phoenix', 'area_code': '602'}
                ],
                'generate': self.generate_usa
            }
        }

    def generate_pakistan(self, prefix):
        return f"+92-{prefix}-{random.randint(1000000, 9999999)}"

    def generate_india(self, prefix):
        return f"+91-{prefix}{random.randint(10000000, 99999999)}"

    def generate_bangladesh(self, prefix):
        return f"+880-{prefix}{random.randint(10000000, 99999999)}"

    def generate_usa(self, area_code):
        return f"+1-{area_code}-{random.randint(200, 999)}-{random.randint(1000, 9999):04d}"

    def generate_number(self, country_key):
        country = self.country_data[country_key]
        location = random.choice(country['locations'])
        
        if country_key == '4':  # USA uses area_code
            return country['generate'](location['area_code']), location['city']
        else:  # Other countries use prefix
            return country['generate'](location['prefix']), location['city']

def print_logo():
    print(r"""
    ╔══════════════════════════════════════════════════╗
    ║     MULTI-COUNTRY PHONE NUMBER GENERATOR        ║
    ║           By the Great Sajju Team              ║
    ╚══════════════════════════════════════════════════╝
    """)

def clear_console():
    os.system('cls' if os.name == 'nt' else 'clear')

def save_to_csv(data, filename=None):
    if not filename:
        filename = f"phone_numbers_{datetime.now().strftime('%Y%m%d_%H%M%S')}.csv"
    
    with open(filename, 'w', newline='', encoding='utf-8') as file:
        writer = csv.writer(file)
        writer.writerow(['Country', 'City', 'Phone Number'])
        for entry in data:
            writer.writerow(entry)
    print(f"\n✅ Data saved to: {filename}")

if __name__ == "__main__":
    clear_console()
    print_logo()
    
    generator = MultiCountryPhoneGenerator()
    
    # Country Selection
    print("\nSelect a country:")
    for key, country in generator.country_data.items():
        print(f"{key}. {country['name']}")
    
    while True:
        country_choice = input("\nEnter country number (1-4): ")
        if country_choice in generator.country_data:
            break
        print("❌ Invalid choice! Please enter 1-4.")
    
    try:
        num_numbers = int(input("\nHow many phone numbers to generate? "))
    except ValueError:
        print("❌ Invalid input! Please enter a number.")
        num_numbers = 1  # Default to 1 if input is invalid
    
    # Generate Data
    csv_data = []
    print("\n📞 Generating numbers...")
    for _ in range(num_numbers):
        phone_number, city = generator.generate_number(country_choice)
        country_name = generator.country_data[country_choice]['name']
        csv_data.append([country_name, city, phone_number])
    
    # Save to CSV
    save_to_csv(csv_data)
    
    # Print generated numbers
    print("\n📋 Generated Numbers:")
    for entry in csv_data:
        print(f"{entry[0]} - {entry[1]}: {entry[2]}")