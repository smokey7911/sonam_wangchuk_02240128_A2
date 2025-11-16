# sonamwangchuk_02240128_A2_PB.py

def bubble_sort_student_names(names):
    n = len(names)
    arr = names.copy()
    swaps = 0
    
    for i in range(n - 1):
        for j in range(0, n - i - 1):
            if arr[j] > arr[j + 1]:
                # Swap if elements are in wrong order
                arr[j], arr[j + 1] = arr[j + 1], arr[j]
                swaps += 1
    
    return arr, swaps

def insertion_sort_scores(scores):
    arr = scores.copy()
    shifts = 0
    
    for i in range(1, len(arr)):
        key = arr[i]
        j = i - 1
        
        # Move elements that are greater than key to one position ahead
        while j >= 0 and key < arr[j]:
            arr[j + 1] = arr[j]
            j -= 1
            shifts += 1
        
        arr[j + 1] = key
    
    return arr, shifts

def quick_sort_book_prices(prices, recursive_calls=0):
    if len(prices) <= 1:
        return prices, recursive_calls
    
    pivot = prices[len(prices) // 2]
    left = [x for x in prices if x < pivot]
    middle = [x for x in prices if x == pivot]
    right = [x for x in prices if x > pivot]
    
    # Count this recursive call and recursive calls from left/right
    recursive_calls += 1
    left_sorted, left_calls = quick_sort_book_prices(left, 0)
    right_sorted, right_calls = quick_sort_book_prices(right, 0)
    
    total_calls = recursive_calls + left_calls + right_calls
    
    return left_sorted + middle + right_sorted, total_calls

def display_sorting_menu():
    print("\n" + "="*50)
    print("        SORTING ALGORITHMS MENU")
    print("="*50)
    print("1. Bubble Sort - Sort Student Names")
    print("2. Insertion Sort - Sort Test Scores")
    print("3. Quick Sort - Sort Book Prices")
    print("4. Exit Program")
    print("="*50)

def main():
    # Hardcoded datasets
    student_names = ["Kado", "Bobchu", "Zamu", "Nado", "Lemo", "Pema", 
                     "Tashi", "Dolma", "Karma", "Sangay", "Dechen", 
                     "Wangmo", "Jigme", "Sonam", "Lhakpa"]
    
    test_scores = [78, 45, 92, 67, 88, 54, 73, 82, 91, 59, 
                   76, 85, 48, 93, 71, 89, 57, 80, 69, 95]
    
    book_prices = [450, 230, 678, 125, 890, 345, 567, 234, 
                   789, 123, 456, 678, 899, 299, 399]
    
    print("SORTING ALGORITHMS PROGRAM")
    print("Welcome to the Sorting Algorithms Implementation!")
    
    while True:
        display_sorting_menu()
        
        try:
            choice = input("Enter your choice (1-4): ").strip()
            
            if not choice:
                print("Error: Please enter a choice.")
                continue
                
            choice = int(choice)
            
            if choice == 1:
                # Bubble Sort for Student Names
                print(f"\nOriginal names: {student_names}")
                print("\nPerforming Bubble Sort...")
                
                sorted_names, swaps = bubble_sort_student_names(student_names)
                
                print(f"Sorted names: {sorted_names}")
                print(f"Number of swaps performed: {swaps}")
                
            elif choice == 2:
                # Insertion Sort for Test Scores
                print(f"\nOriginal scores: {test_scores}")
                print("\nPerforming Insertion Sort...")
                
                sorted_scores, shifts = insertion_sort_scores(test_scores)
                
                print(f"Sorted scores: {sorted_scores}")
                print(f"Number of shifts performed: {shifts}")
                
                # Display top 5 scores
                print("\n TOP 5 SCORES:")
                for i, score in enumerate(sorted_scores[-5:][::-1], 1):
                    print(f"{i}. {score}")
                
            elif choice == 3:
                # Quick Sort for Book Prices
                print(f"\nOriginal prices: {book_prices}")
                print("\nPerforming Quick Sort...")
                
                sorted_prices, recursive_calls = quick_sort_book_prices(book_prices)
                
                print(f"Sorted prices: {sorted_prices}")
                print(f"Recursive calls made: {recursive_calls}")
                
            elif choice == 4:
                print("Thank you for using the sorting program!")
                break
            else:
                print("Error: Please enter a number between 1 and 4.")
                
        except ValueError:
            print("Error: Please enter a valid number.")
        
        # Ask if user wants to continue (except when exiting)
        if choice != 4:
            while True:
                continue_choice = input("\nWould you like to perform another sort? (y/n): ").lower().strip()
                if continue_choice in ['y', 'yes']:
                    break
                elif continue_choice in ['n', 'no']:
                    print("Thank you for using the sorting program!")
                    return
                else:
                    print("Please enter 'y' or 'n'.")

if __name__ == "__main__":
    main()