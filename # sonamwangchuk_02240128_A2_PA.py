# sonamwangchuk_02240128_A2_PA.py
def is_perfect_number(num):
    """
    Check if a number is a perfect number.
    A perfect number equals the sum of its proper divisors.
    """
    if num < 1:
        return False
    divisors_sum = 0
    for i in range(1, num):
        if num % i == 0:
            divisors_sum += i
    return divisors_sum == num

def perfect_number_sum_calculator():
    """Calculate sum of all perfect numbers in a given range."""
    try:
        start = int(input("Enter start of range: "))
        end = int(input("Enter end of range: "))
        
        if start > end:
            print("Error: Start cannot be greater than end.")
            return
        
        total = 0
        perfect_numbers = []
        for num in range(start, end + 1):
            if is_perfect_number(num):
                perfect_numbers.append(num)
                total += num
        
        print(f"Perfect numbers in range: {perfect_numbers}")
        print(f"Sum of perfect numbers: {total}")
        
    except ValueError:
        print("Error: Please enter valid integers.")

def weight_unit_converter():
    """Convert between kilograms and pounds."""
    try:
        value = float(input("Enter weight value: "))
        direction = input("Enter 'K' for kg to lbs, 'P' for lbs to kg: ").upper()
        
        if direction == 'K':
            result = value * 2.20462
            print(f"{value} kg = {result:.2f} lbs")
        elif direction == 'P':
            result = value / 2.20462
            print(f"{value} lbs = {result:.2f} kg")
        else:
            print("Error: Please enter 'K' or 'P'.")
            
    except ValueError:
        print("Error: Please enter a valid number.")

def vowel_counter():
    """Count vowels in a string."""
    text = input("Enter a string: ")
    vowels = "aeiouAEIOU"
    count = sum(1 for char in text if char in vowels)
    print(f"Number of vowels: {count}")

def average_and_range_finder():
    """Find average and range of a series of numbers."""
    try:
        count = int(input("How many numbers do you want to enter? "))
        if count <= 0:
            print("Error: Please enter a positive number.")
            return
        
        numbers = []
        for i in range(count):
            num = float(input(f"Enter number {i+1}: "))
            numbers.append(num)
        
        average = sum(numbers) / len(numbers)
        num_range = max(numbers) - min(numbers)
        
        print(f"Numbers: {numbers}")
        print(f"Average: {average:.2f}")
        print(f"Range: {num_range:.2f}")
        
    except ValueError:
        print("Error: Please enter valid numbers.")

def string_reverser_with_word_count():
    """Reverse a string and count words."""
    text = input("Enter a string: ")
    
    # Reverse the string
    reversed_string = text[::-1]
    
    # Count words (handle multiple spaces)
    words = text.split()
    word_count = len(words)
    
    print(f"Reversed string: {reversed_string}")
    print(f"Word count: {word_count}")

def specific_word_counter():
    """Count specific words in a text file."""
    import urllib.request
    import ssl
    
    # Bypass SSL verification for simplicity (not recommended for production)
    ssl._create_default_https_context = ssl._create_unverified_context
    
    try:
        url = "https://qist.github.com/konrados/a1289ade329ac6f4598ebf5ee3dbcb3c"
        
        # Fetch content from URL
        with urllib.request.urlopen(url) as response:
            content = response.read().decode('utf-8')
        
        # Target words to count
        target_words = ["is", "are", "has", "have"]
        
        # Convert to lowercase for case-insensitive counting
        content_lower = content.lower()
        
        # Count occurrences
        counts = {}
        for word in target_words:
            counts[word] = content_lower.split().count(word)
        
        # Display results
        print("Word counts:")
        for word, count in counts.items():
            print(f"'{word}': {count}")
            
    except Exception as e:
        print(f"Error fetching file: {e}")
        print("Please check the URL or internet connection.")

def display_menu():
    """Display the main menu."""
    print("\n" + "="*50)
    print("Select a function (1-6):")
    print("1. Calculate sum of perfect numbers")
    print("2. Convert weight units")
    print("3. Count vowels in string")
    print("4. Find average and range of numbers")
    print("5. Reverse string and count words")
    print("6. Count specific words in text file")
    print("7. Exit program")
    print("="*50)

def main():
    """Main program loop."""
    print("Welcome to the Function Calculator!")
    
    while True:
        display_menu()
        
        try:
            choice = int(input("Enter your choice: "))
            
            if choice == 1:
                perfect_number_sum_calculator()
            elif choice == 2:
                weight_unit_converter()
            elif choice == 3:
                vowel_counter()
            elif choice == 4:
                average_and_range_finder()
            elif choice == 5:
                string_reverser_with_word_count()
            elif choice == 6:
                specific_word_counter()
            elif choice == 7:
                print("Thank you for using the program. Goodbye!")
                break
            else:
                print("Error: Please enter a number between 1 and 7.")
                
        except ValueError:
            print("Error: Please enter a valid number.")
        
        # Ask if user wants to continue (except when exiting)
        if choice != 7:
            continue_choice = input("\nWould you like to try another function? (y/n): ").lower()
            if continue_choice != 'y':
                print("Thank you for using the program. Goodbye!")
                break

if __name__ == "__main__":
    main()