class House:
    def __init__(self, numberOfBedrooms, color):
        """
        Initialize a House object with number of bedrooms and color
        
        Args:
            numberOfBedrooms (int): Number of bedrooms in the house
            color (str): Color of the house
        """
        self.numberOfBedrooms = numberOfBedrooms
        self.color = color
    
    def get_number_of_bedrooms(self):
        """Get the number of bedrooms"""
        return self.numberOfBedrooms
    
    def get_color(self):
        """Get the color of the house"""
        return self.color
    
    def set_number_of_bedrooms(self, numberOfBedrooms):
        """Set the number of bedrooms"""
        self.numberOfBedrooms = numberOfBedrooms
    
    def set_color(self, color):
        """Set the color of the house"""
        self.color = color
    
    def __str__(self):
        """String representation of the House object"""
        return f"House with {self.numberOfBedrooms} bedrooms and {self.color} color"
    
    def __repr__(self):
        """Detailed string representation of the House object"""
        return f"House(numberOfBedrooms={self.numberOfBedrooms}, color='{self.color}')"


# Example usage
if __name__ == "__main__":
    # Create two house objects
    myHouse = House(3, "blue")
    yourHouse = House(2, "green")
    
    # Display information about both houses
    print("=== House Information ===")
    print(f"My House: {myHouse}")
    print(f"Your House: {yourHouse}")
    
    print("\n=== Detailed Information ===")
    print(f"My House - Bedrooms: {myHouse.get_number_of_bedrooms()}, Color: {myHouse.get_color()}")
    print(f"Your House - Bedrooms: {yourHouse.get_number_of_bedrooms()}, Color: {yourHouse.get_color()}")
    
    # Modify properties example
    print("\n=== After Modification ===")
    myHouse.set_number_of_bedrooms(4)
    myHouse.set_color("red")
    yourHouse.set_color("yellow")
    
    print(f"Updated My House: {myHouse}")
    print(f"Updated Your House: {yourHouse}")
