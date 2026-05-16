def main():
    """
    A simple script to sort user-provided numbers in ascending order.
    """
    print("--- Number Sorter ---")
    try:
        # Get input from the user
        raw_input = input("Enter a list of numbers (separated by spaces or commas): ")
        
        # Clean and split the input
        # We replace commas with spaces to handle both '1,2,3' and '1 2 3'
        clean_input = raw_input.replace(',', ' ').split()
        
        # Convert the split strings into numbers (floats to allow decimals)
        numbers = [float(n) for n in clean_input]
        
        if not numbers:
            print("No numbers were entered.")
            return

        # Sort the list in-place (ascending order by default)
        numbers.sort()
        
        # Format the output to look clean
        # If numbers are whole, display as ints for better readability
        formatted_numbers = [int(n) if n.is_integer() else n for n in numbers]
        
        print("\nSorted numbers in ascending order:")
        print(formatted_numbers)
        
    except ValueError:
        print("\nError: Please make sure you only enter valid numbers.")

if __name__ == "__main__":
    main()
