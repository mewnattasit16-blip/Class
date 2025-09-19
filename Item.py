class Item:
    def __init__(self, name="", price=0.0, quantity=1, category="General"):
        """
        Initialize an Item object with basic information
        
        Args:
            name (str): Item's name (default: "")
            price (float): Item's price (default: 0.0)
            quantity (int): Quantity of the item (default: 1)
            category (str): Item's category (default: "General")
        """
        self.name = name
        self.__price = float(price)  # Private variable for price, default 0
        self.quantity = quantity
        self.category = category
        self.description = ""  # Item description
        self.is_available = True  # Availability status
    
    def get_name(self):
        """Get the item's name"""
        return self.name
    
    def get_price(self):
        """Get the item's price"""
        return self.__price
    
    def getPrice(self):
        """Public method to get the item's price"""
        return self.__price
    
    def get_quantity(self):
        """Get the item's quantity"""
        return self.quantity
    
    def get_category(self):
        """Get the item's category"""
        return self.category
    
    def get_description(self):
        """Get the item's description"""
        return self.description
    
    def is_item_available(self):
        """Check if the item is available"""
        return self.is_available
    
    def set_name(self, name):
        """Set the item's name"""
        self.name = name
    
    def set_price(self, price):
        """Set the item's price"""
        if price >= 0:
            self.__price = float(price)
        else:
            print("Price cannot be negative")
    
    def setPrice(self, p):
        """Public method to set the item's price"""
        if p >= 0:
            self.__price = float(p)
        else:
            print("Price cannot be negative")
    
    def setPriceFromUser(self):
        """Public method to set price from user input"""
        while True:
            try:
                user_input = input(f"Enter price for '{self.name}': $")
                price = float(user_input)
                if price >= 0:
                    self.__price = price
                    print(f"Price set to ${self.__price:.2f}")
                    break
                else:
                    print("Price cannot be negative. Please try again.")
            except ValueError:
                print("Invalid input. Please enter a valid number.")
    
    def set_quantity(self, quantity):
        """Set the item's quantity"""
        if quantity >= 0:
            self.quantity = quantity
        else:
            print("Quantity cannot be negative")
    
    def set_category(self, category):
        """Set the item's category"""
        self.category = category
    
    def set_description(self, description):
        """Set the item's description"""
        self.description = description
    
    def set_availability(self, is_available):
        """Set the item's availability"""
        self.is_available = is_available
    
    def add_quantity(self, amount):
        """Add quantity to the item"""
        if amount > 0:
            self.quantity += amount
        else:
            print("Amount must be positive")
    
    def remove_quantity(self, amount):
        """Remove quantity from the item"""
        if amount > 0 and amount <= self.quantity:
            self.quantity -= amount
        else:
            print("Invalid amount or insufficient quantity")
    
    def calculate_total_price(self):
        """Calculate total price (price * quantity)"""
        return self.__price * self.quantity
    
    def apply_discount(self, discount_percentage):
        """Apply discount to the item price"""
        if 0 <= discount_percentage <= 100:
            self.__price = self.__price * (1 - discount_percentage / 100)
        else:
            print("Discount percentage must be between 0 and 100")
    
    def get_item_info(self):
        """Get complete item information"""
        status = "Available" if self.is_available else "Not Available"
        return f"Name: {self.name}, Price: ${self.__price:.2f}, Quantity: {self.quantity}, Category: {self.category}, Status: {status}"
    
    def __str__(self):
        """String representation of the Item object"""
        return f"Item: {self.name} - ${self.__price:.2f} (Qty: {self.quantity})"
    
    def __repr__(self):
        """Detailed string representation of the Item object"""
        return f"Item(name='{self.name}', price={self.__price}, quantity={self.quantity}, category='{self.category}')"


# Example usage
if __name__ == "__main__":
    # Create item objects
    item1 = Item("Laptop", 999.99, 5, "Electronics")
    item2 = Item("Book", 19.99, 10, "Education")
    item3 = Item("Coffee Mug", 12.50, 1, "Kitchen")
    
    # Display information about items
    print("=== Item Information ===")
    print(f"Item 1: {item1}")
    print(f"Item 2: {item2}")
    print(f"Item 3: {item3}")
    
    # Set descriptions
    item1.set_description("High-performance gaming laptop")
    item2.set_description("Python programming book")
    item3.set_description("Ceramic coffee mug with logo")
    
    # Display detailed information
    print("\n=== Detailed Information ===")
    print(item1.get_item_info())
    print(item2.get_item_info())
    print(item3.get_item_info())
    
    # Calculate total prices
    print(f"\n=== Total Prices ===")
    print(f"Total for {item1.get_name()}: ${item1.calculate_total_price():.2f}")
    print(f"Total for {item2.get_name()}: ${item2.calculate_total_price():.2f}")
    print(f"Total for {item3.get_name()}: ${item3.calculate_total_price():.2f}")
    
    # Modify quantities and apply discount
    print("\n=== After Modifications ===")
    item1.add_quantity(2)  # Add 2 more laptops
    item2.remove_quantity(3)  # Remove 3 books
    item3.apply_discount(20)  # Apply 20% discount
    
    print(f"Updated {item1.get_name()}: {item1}")
    print(f"Updated {item2.get_name()}: {item2}")
    print(f"Updated {item3.get_name()}: {item3}")
    
    # Check availability
    item3.set_availability(False)
    print(f"\n{item3.get_name()} availability: {item3.is_item_available()}")
    print(f"Updated {item3.get_name()} info: {item3.get_item_info()}")
    
    # Demonstrate public constructor with default price = 0
    print("\n=== Public Constructor with Default Price ===")
    default_item = Item()  # Creates item with price = 0
    print(f"Default item: {default_item}")
    print(f"Default item price: ${default_item.get_price()}")
    
    # Create item with only name, price will be 0
    named_item = Item("New Product")
    print(f"Named item: {named_item}")
    print(f"Named item price: ${named_item.get_price()}")
    
    # Set price later
    named_item.set_price(25.99)
    print(f"After setting price: {named_item}")
    
    # Demonstrate getPrice() method
    print(f"\n=== Using getPrice() Method ===")
    print(f"Price using getPrice(): ${named_item.getPrice()}")
    print(f"Price using get_price(): ${named_item.get_price()}")
    
    # Both methods return the same value
    print(f"Both methods return same value: {named_item.getPrice() == named_item.get_price()}")
    
    # Demonstrate setPrice(float p) method
    print(f"\n=== Using setPrice(float p) Method ===")
    test_item = Item("Test Product")
    print(f"Initial price: ${test_item.getPrice()}")
    
    # Set price using setPrice(float p)
    test_item.setPrice(50.75)
    print(f"After setPrice(50.75): ${test_item.getPrice()}")
    
    # Set price using different float values
    test_item.setPrice(100.0)
    print(f"After setPrice(100.0): ${test_item.getPrice()}")
    
    # Test with negative value (should show error message)
    print("Testing with negative value:")
    test_item.setPrice(-10.5)  # This will print error message
    print(f"Price after negative value: ${test_item.getPrice()}")  # Should remain 100.0
    
    # Demonstrate user input for price
    print(f"\n=== User Input for Price ===")
    user_item = Item("User Product")
    print(f"Created item: {user_item}")
    
    # Uncomment the line below to test user input
    # user_item.setPriceFromUser()
    # print(f"Final item: {user_item}")
    
    print("To test user input, uncomment the setPriceFromUser() line in the code")
