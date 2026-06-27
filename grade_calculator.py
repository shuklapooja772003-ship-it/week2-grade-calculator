# Name: Pooja Shukla (Feel free to update this!)
# Project: Comprehensive Student Grade Calculator
# Description: A terminal-based system to manage student marks, calculate grades, 
#              compute class statistics, search records, and export reports.

import os

# --- ANSI Color Codes for Formatting ---
BLUE = "\033[94m"
GREEN = "\033[92m"
YELLOW = "\033[93m"
RED = "\033[91m"
BOLD = "\033[1m"
RESET = "\033[0m"

# Global data storage
students_data = []

# --- Step 2: Define Grading System & Comments ---
def get_grade(average):
    """Determines alphabetical grade based on average score."""
    if average >= 90:
        return 'A'
    elif average >= 80:
        return 'B'
    elif average >= 70:
        return 'C'
    elif average >= 60:
        return 'D'
    else:
        return 'F'

def get_grade_comment(grade):
    """Provides personalized comments and color coding based on the grade."""
    if grade == 'A':
        return f"{GREEN}Excellent! Exceptional academic performance.{RESET}"
    elif grade == 'B':
        return f"{BLUE}Very Good! Consistent and high-quality work.{RESET}"
    elif grade == 'C':
        return f"{YELLOW}Good! Solid understanding, but room to grow.{RESET}"
    elif grade == 'D':
        return f"{YELLOW}Passing. Needs significant improvement.{RESET}"
    else:
        return f"{RED}Fail. Academic remediation recommended.{RESET}"

# --- Input Validation Helpers ---
def get_positive_int(prompt):
    """Validates and returns a positive integer."""
    while True:
        try:
            value = int(input(prompt))
            if value <= 0:
                print(f"{RED}Error: Please enter a number greater than 0.{RESET}")
                continue
            return value
        except ValueError:
            print(f"{RED}Invalid input! Please enter a valid integer.{RESET}")

def get_valid_mark(prompt):
    """Validates and returns a score between 0 and 100."""
    while True:
        try:
            mark = float(input(prompt))
            if 0 <= mark <= 100:
                return mark
            print(f"{RED}Error: Marks must be between 0 and 100.{RESET}")
        except ValueError:
            print(f"{RED}Invalid input! Please enter a numerical score.{RESET}")

# --- Core Features ---
def collect_student_data():
    """Steps 3, 4 & 5: Gathers inputs, validates data, processes results, and stores them."""
    print(f"\n{BOLD}=== Data Collection Mode ==={RESET}")
    num_students = get_positive_int("How many students do you want to process? ")
    
    for i in range(1, num_students + 1):
        print(f"\n--- Student {i} of {num_students} ---")
        name = input("Enter student name: ").strip().title()
        while not name:
            print(f"{RED}Name cannot be empty!{RESET}")
            name = input("Enter student name: ").strip().title()
            
        # Collect marks for 3 subjects
        m1 = get_valid_mark("Enter Math mark: ")
        m2 = get_valid_mark("Enter Science mark: ")
        m3 = get_valid_mark("Enter English mark: ")
        
        # Calculations
        total = m1 + m2 + m3
        avg = round(total / 3, 2)
        grade = get_grade(avg)
        comment = get_grade_comment(grade)
        
        # Store comprehensive dictionary element inside the global list
        student_record = {
            "name": name,
            "math": m1,
            "science": m2,
            "english": m3,
            "average": avg,
            "grade": grade,
            "comment": comment
        }
        students_data.append(student_record)
    
    print(f"\n{GREEN}Successfully added {num_students} student record(s)!{RESET}")

def display_results_and_stats():
    """Step 6: Displays formatted records table and class statistics."""
    if not students_data:
        print(f"{RED}No student records found. Please enter data first (Option 1).{RESET}")
        return

    # Formatted Student Records Table
    print(f"\n{BOLD}==========================================================================================")
    print(f"{'STUDENT NAME':<18} | {'MATH':<6} | {'SCI':<6} | {'ENG':<6} | {'AVERAGE':<8} | {'GRADE':<5} | {'ACADEMIC COMMENT'}")
    print(f"=========================================================================================={RESET}")
    
    averages = []
    for s in students_data:
        # Colorize grades for output visual flair
        g = s['grade']
        color = GREEN if g == 'A' else (BLUE if g == 'B' else (YELLOW if g in ['C', 'D'] else RED))
        color_grade = f"{color}{g}{RESET}"
        
        print(f"{s['name']:<18} | {s['math']:<6} | {s['science']:<6} | {s['english']:<6} | {s['average']:<8} | {color_grade:<14} | {s['comment']}")
        averages.append(s['average'])
        
    # Statistical Compilations
    class_avg = round(sum(averages) / len(averages), 2)
    highest_avg = max(averages)
    lowest_avg = min(averages)
    
    print(f"{BOLD}=========================================================================================={RESET}")
    print(f"\n{BOLD}📊 CLASS STATISTICS{RESET}")
    print(f"• Total Students Processed : {len(students_data)}")
    print(f"• Overall Class Average    : {BLUE}{class_avg}%{RESET}")
    print(f"• Highest Student Average  : {GREEN}{highest_avg}%{RESET}")
    print(f"• Lowest Student Average   : {RED}{lowest_avg}%{RESET}")
    print(f"{BOLD}=========================================================================================={RESET}")

def search_student():
    """Step 7A: Search module for finding specific individual data profiles."""
    if not students_data:
        print(f"{RED}No data available to search through yet.{RESET}")
        return
        
    query = input("\nEnter the student name to search for: ").strip().title()
    found = False
    
    for s in students_data:
        if s['name'] == query:
            print(f"\n{GREEN}✨ Record Found!{RESET}")
            print(f"• Name           : {s['name']}")
            print(f"• Subject Scores : Math: {s['math']} | Science: {s['science']} | English: {s['english']}")
            print(f"• Final Average  : {s['average']}%")
            print(f"• Assigned Grade : {s['grade']}")
            print(f"• Remarks        : {s['comment']}")
            found = True
            break
            
    if not found:
        print(f"{RED}No records match the name '{query}'.{RESET}")

def save_to_file():
    """Step 7C: Exports structural text logs cleanly into a external file profile."""
    if not students_data:
        print(f"{RED}No existing metrics to export to file system database.{RESET}")
        return
        
    filename = "grade_report.txt"
    try:
        with open(filename, "w") as f:
            f.write("=====================================================================\n")
            f.write("                     OFFICIAL ACADEMIC REPORT\n")
            f.write("=====================================================================\n")
            f.write(f"{'STUDENT NAME':<18} | {'MATH':<6} | {'SCI':<6} | {'ENG':<6} | {'AVERAGE':<8} | {'GRADE'}\n")
            f.write("---------------------------------------------------------------------\n")
            
            averages = []
            for s in students_data:
                f.write(f"{s['name']:<18} | {s['math']:<6} | {s['science']:<6} | {s['english']:<6} | {s['average']:<8} | {s['grade']}\n")
                averages.append(s['average'])
                
            f.write("=====================================================================\n")
            f.write("\nAGGREGATED SUMMARY STATUS:\n")
            f.write(f"• Total Sample Profile Sizes : {len(students_data)} Students\n")
            f.write(f"• Combined Group Mean score  : {round(sum(averages)/len(averages), 2)}%\n")
            f.write(f"• Peak Cap Score performance : {max(averages)}%\n")
            f.write(f"• Floor Cap score performance: {min(averages)}%\n")
            
        print(f"{GREEN}💾 Report safely saved locally as '{filename}'!{RESET}")
    except IOError as e:
        print(f"{RED}Critical System Write Failure: Unable to store documentation file. {e}{RESET}")

# --- Step 7D: Main Menu Interface Hub ---
def main_menu():
    while True:
        print(f"\n{BOLD}🏫 MAIN SYSTEM MENU{RESET}")
        print("1. Add New Student Marks Data")
        print("2. Display Grade Sheets & Class Statistics")
        print("3. Search for Individual Student Profile")
        print("4. Export Academic Summary to text file (.txt)")
        print("5. Exit System Platform")
        
        choice = input("\nSelect your desired option (1-5): ").strip()
        
        if choice == '1':
            collect_student_data()
        elif choice == '2':
            display_results_and_stats()
        elif choice == '3':
            search_student()
        elif choice == '4':
            save_to_file()
        elif choice == '5':
            print(f"\n{GREEN}Thank you for optimizing with our tracking framework. Goodbye!{RESET}")
            break
        else:
            print(f"{RED}Invalid Choice. Please input an option from 1 to 5.{RESET}")

if __name__ == "__main__":
    # Standard header on initialization Execution Block
    print(f"{BLUE}{BOLD}====================================================")
    print("      Welcome to the Grade Processing System ")
    print(f"===================================================={RESET}")
    main_menu()