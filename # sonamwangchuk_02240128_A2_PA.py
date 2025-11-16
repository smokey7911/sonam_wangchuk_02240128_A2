# sonamwangchuk_02240128_A2_PA.py
def linear_search_student_id(student_ids, target_id):
    comparisons = 0
    for index, student_id in enumerate(student_ids):
        comparisons += 1
        if student_id == target_id:
            return index + 1, comparisons  # 1-indexed position
    
    return -1, comparisons  # Not found

def binary_search_scores(scores, target_score):
    comparisons = 0
    low = 0
    high = len(scores) - 1
    
    while low <= high:
        comparisons += 1
        mid = (low + high) // 2
        
        if scores[mid] == target_score:
            return mid + 1, comparisons  # 1-indexed position
        elif scores[mid] < target_score:
            low = mid + 1
        else:
            high = mid - 1
    
    return -1, comparisons  # Not found

def display_search_menu():
    """Display the search algorithms menu."""
    print("\n" + "="*50)
    print("        SEARCHING ALGORITHMS MENU")
    print("="*50)
    print("1. Linear Search - Find Student ID")
    print("2. Binary Search - Find Score")
    print("3. Exit Program")
    print("="*50)

def main():
    # Hardcoded datasets
    student_ids = [1001, 1005, 1002, 1008, 1003, 1010, 1004, 1009, 
                   1007, 1012, 1015, 1006, 1011, 1013, 1014, 1016, 
                   1017, 1018, 1019, 1020]
    
    scores = [45, 52, 58, 63, 67, 72, 75, 78, 82, 85, 
              88, 90, 92, 95, 98, 100, 105, 108, 110, 115]
    
    print("SEARCHING ALGORITHMS PROGRAM")
    print("Welcome to the Search Algorithms Implementation!")
    
    while True:
        display_search_menu()
        
        try:
            choice = input("Enter your choice (1-3): ").strip()
            
            if not choice:
                print("Error: Please enter a choice.")
                continue
                
            choice = int(choice)
            
            if choice == 1:
                # Linear Search for Student ID
                print(f"\nSearching in the list: {student_ids}")
                try:
                    target_id = int(input("Enter Student ID to search: "))
                    
                    position, comparisons = linear_search_student_id(student_ids, target_id)
                    
                    if position != -1:
                        print(f"Result: Student ID {target_id} found at position {position}")
                    else:
                        print(f"Result: Student ID {target_id} not found")
                    print(f"Comparisons made: {comparisons}")
                    
                except ValueError:
                    print("Error: Please enter a valid Student ID number.")
                    
            elif choice == 2:
                # Binary Search for Score
                print(f"\nSorted scores: {scores}")
                try:
                    target_score = int(input("Enter score to search: "))
                    
                    position, comparisons = binary_search_scores(scores, target_score)
                    
                    if position != -1:
                        print(f"Result: Score {target_score} found at position {position}")
                    else:
                        print(f"Result: Score {target_score} not found")
                    print(f"Comparisons made: {comparisons}")
                    
                except ValueError:
                    print("Error: Please enter a valid score number.")
                    
            elif choice == 3:
                print("Thank you for using the search program!")
                break
            else:
                print("Error: Please enter a number between 1 and 3.")
                
        except ValueError:
            print("Error: Please enter a valid number.")
        
        # Ask if user wants to continue (except when exiting)
        if choice != 3:
            while True:
                continue_choice = input("\nWould you like to perform another search? (y/n): ").lower().strip()
                if continue_choice in ['y', 'yes']:
                    break
                elif continue_choice in ['n', 'no']:
                    print("Thank you for using the search program!")
                    return
                else:
                    print("Please enter 'y' or 'n'.")

if __name__ == "__main__":
    main()