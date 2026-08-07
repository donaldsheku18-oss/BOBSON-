# # # # # students = []
# # # # # while True:
# # # # #     print("\n1. Add Student")
# # # # #     print("2. View Students")
# # # # #     print("3. Average Score")
# # # # #     print("4. Highest Score")
# # # # #     print("5. Exit")

# # # # #     choice = input("Choose option: ")

# # # # #     if choice == "1":
# # # # #         name = input("Name: ")
# # # # #         student_id = input("ID: ")
# # # # #         score = float(input("Score: "))
# # # # #         students.append({"name": name, "id": student_id, "score": score})

# # # # #     elif choice == "2":
# # # # #         for s in students:
# # # # #             print(s)

# # # # #     elif choice == "3":
# # # # #         if students:
# # # # #             avg = sum(s["score"] for s in students) / len(students)
# # # # #             print("Average score:", avg)
# # # # #         else:
# # # # #             print("No records")

# # # # #     elif choice == "4":
# # # # #         if students:
# # # # #             highest = max(students, key=lambda x: x["score"])
# # # # #             print("Highest:", highest)
# # # # #         else:
# # # # #             print("No records")

# # # # #     elif choice == "5":
# # # # #         break    


# # # # # print("Hello!! my name is Donald Sheku")
# # # # # print("Hello!!", "My name is Donald Sheku")
# # # # # first_name = 'Donald'
# # # # # Last_name = 'Sheku'
# # # # # full_name = first_name + " " + Last_name
# # # # # print(full_name)

# # # # # Username = 'Donald Sheku'
# # # # # Password = "Marian"
# # # # # attempt = 3
# # # # # while True:
# # # # #     Name = input("Enter user name")
# # # # #     Code = input("Enter user password")
# # # # #     if Name == Username and Code == Password:
# # # # #         print('access granted')
# # # # #     else:
# # # # #         attempt -= 1
# # # # #         print(F"Access Denied you have{attempt} remaining ")
# # # # #     if attempt == 0:
# # # # #        break

# # # # # queue = []
# # # # # while True:
# # # # #     print("\n 1. Add New patient")
# # # # #     print("2. Serve Patients")
# # # # #     print("3. Display current Queue")
# # # # #     print("4. Exit")
    
# # # # #     choice = int(input("Select one of the above"))
# # # # #     if choice == 1:
# # # # #         name = input("Enter Patient Fullname")
# # # # #         queue.append(name)
# # # # #     elif choice == 2:
# # # # #         if queue:
# # # # #             print("serving:", queue.pop(0))
# # # # #         else:
# # # # #             print("Queue is Empty")
# # # # #     elif choice == 3:
# # # # #         print(queue)
# # # # #     else:
# # # # #         print("Queue is empty")
# # # # #     if choice == 4:
# # # # #         break


# # # # # text = "programming" .replace('programming', 'Java')
# # # # # print(text)


# # # # # Student = []
# # # # # Modules = (
# # # # #     "Computerized Mathematics"
# # # # #     "Structured Programming"
# # # # #     "Intoduction to Database"
# # # # #     "Introduction to Multimedia"
# # # # # )
# # # # # while True :
# # # # #     print("=" * 50)
# # # # #     print("                  STUDENT RECORD SYSTEM         ")
# # # # #     print("=" * 50)
# # # # #     print("1. Add new student records")
# # # # #     print("2. view student records")
# # # # #     print("3. Exit")
    
# # # # #     choice = int (input("Select one of the options"))
# # # # #     if choice == 1:
# # # # #         name = input("Enter Student Name")
# # # # #         for sub in Modules:
# # # # #             while True:
# # # # #              try:  
# # # # #                  marks = int (input(f"Enter Mark for{sub}"))
# # # # #                  if marks>=0 and marks <= 100:
# # # # #                   print("Grade accepted")
# # # # #                  break
    
# # # # #              except valueError:
# # # # #                 print("Enter Valid number")
# # # # #     if choice == 2:            
# # # # #          if marks >= 90 and marks <= 100:
# # # # #              print(F" {sub}: A")
# # # # #          elif marks>= 80 and marks <= 89:
# # # # #           print(f"{sub} : B")
# # # # #          else: 
# # # # #           print(F"{sub}: C")
          
          
# # # # Modules = (
# # # #     "Structured Programming",
# # # #     "Introduction to Database",
# # # #     "Introduction to Multimedia"
# # # # )

# # # # # # A dictionary to temporarily store the student's marks
# # # # # student_records = {}

# # # # # while True:
# # # # #     print("=" * 50)
# # # # #     print("               STUDENT RECORD SYSTEM")
# # # # #     print("=" * 50)
# # # # #     print("1. Add new student records")
# # # # #     print("2. View student records")
# # # # #     print("3. Exit")
    
# # # # #     choice = input("Select one of the options: ")
    
# # # # #     if choice == "1":
# # # # #         name = input("Enter Student Name: ")
# # # # #         student_records[name] = {} # Create a nested dictionary for this student
        
# # # # #         for sub in Modules:
# # # # #             while True:
# # # # #                 try:
# # # # #                     marks = int(input(f"Enter Mark for {sub}: "))
# # # # #                     if 0 <= marks <= 100:
# # # # #                         print("Grade accepted")
# # # # #                         # Store the mark under the student's name and subject
# # # # #                         student_records[name][sub] = marks
# # # # #                         break
# # # # #                     else:
# # # # #                         print("Please enter a mark between 0 and 100.")
# # # # #                 except ValueError:
# # # # #                     print("Enter Valid number")
                    
# # # # #     elif choice == "2":
# # # # #         search_name = input("Enter Student Name to view records: ")
# # # # #         if search_name in student_records:
# # # # #             print(f"\nRecords for {search_name}:")
# # # # #             for sub, marks in student_records[search_name].items():
# # # # #                 if 90 <= marks <= 100:
# # # # #                     grade = "A"
# # # # #                 elif 80 <= marks <= 89:
# # # # #                     grade = "B"
# # # # #                 else:
# # # # #                     grade = "C"
# # # # #                 print(f"{sub}: {grade} ({marks} marks)")
# # # # #         else:
# # # # #             print("Student not found.")
            
# # # # #     elif choice == "3":
# # # # #         print("Exiting system. Goodbye!")
# # # # #         break
# # # # #     else:
# # # # #         print("Invalid choice, please select 1, 2, or 3.")
        
        

# # # # create a terminal programming that accepts an input that asks user to choose one of their parents to write about. And at the end of the day 
# # # # write a respectful passage for them
# # # # # while True:
# # # #    choice = input("who will you like to talk about Mother or Father").upper()
# # # #    try:
# # # #       if choice == 'FATHER' :
# # # #           preposition == "He"
# # # #           print("You choose father")
# # # #           break
# # # #       elif choice == "MOTHER":
# # # #           preposition == "she"
# # # #           print("You choose mother")
# # # #    except ValueError:
# # # #         print("Choose Either Mother or Father")
# # # #         break
        
# # # # name = input(f"What the name of your{choice}")  
# # # # Age = int(input(f"How old is your {choice}"))
# # # # children = int(input("How many children those she have"))

# # # # print("The name of my {choice}" , name  + preposition, "is {age} old", preposition "has  {children}" )

# # # # while True:
# # # #     choice = input("Who would you like to talk about (Mother or Father)? ").strip().upper()
    
# # # #     if choice == 'FATHER':
# # # #         preposition = "He"
# # # #         print("You chose Father.")
# # # #         break  
# # # #     elif choice == 'MOTHER':
# # # #         preposition = "She"
# # # #         print("You chose Mother.")
# # # #         break  
# # # #     else:
# # # #         print("Invalid input. Please choose either Mother or Father.")

# # # # choice_display = choice.capitalize()

# # # # name = input(f"What is the name of your {choice_display}? ")
# # # # age = int(input(f"How old is your {choice_display}? "))
# # # # children = int(input(f"How many children does {preposition.lower()} have? "))

# # # # # Using concatenation (+) for the final print statement
# # # # print("\nThe name of my " + choice_display + " is " + name + ". " + preposition + " is " + str(age) + " years old, and " + preposition.lower() + " has " + str(children) + " children.")    



# # # # fruits = ["Apple", "Orange", "Banana"]

# # # # print(len(fruits))

# # # # Games = ["Tiles Game", "piano Game", "cJ 2026"]
# # # # print(Games)

# # # # movies = []

# # # # movie1 = input("Enter the name of the First movie")

# # # # movie2 = input("Enter the name of the Second movie")
# # # # movie3 = input("Enter the name of the Third movie")

# # # # movies.append(movie1)
# # # # movies.append(movie2)
# # # # movies.append(movie3)

# # # # print(movies)
 
# # # # subjects = []
# # # # for i in range(2):
# # # #  subject = input("Enter a subject")
# # # #  subjects.append(subject)
# # # # print("\n You Study")
# # # # for i in range(len(subjects)):
# # # #     print(i + 1, ".", subjects[i])

# # # # families = []
# # # # for i in range(3):
# # # #  family = input("Enter names of family members")
# # # #  families.append(family)
# # # # for i in range(len(families)):
# # # #  print(i + 1, ".", families[i])

# # # # numbers = [12, 45, 7, 89,23]

# # # # largest = numbers[0]
# # # # for num in numbers:
# # # #    if num > largest:
# # # #     largest = num
# # # # print(largest)

# # # # numbers = [32, 11, 76, 4, 50]
# # # # smallest = numbers[0]
# # # # for num in numbers:
# # # #  if num < smallest:
# # # #      smallest = num
# # # # print(smallest)

# # # # numbers = [3, 8, 12, 7, 5, 10]

# # # # count = 0
# # # # for num in numbers:
# # # #     if num % 2 == 0:
# # # #         count += 1
# # # # print("Even numbers:" ,count)


# # # # numbers = [11, 24, 17, 8, 9, 30, 41]
# # # # count = 0
# # # # for num in numbers:
# # # #     if num % 2 == 1:
# # # #         count += 1
# # # # print("odd numbers are" , count)


# # # # scores = []
# # # # for i in range(5):
# # # #     score = int(input("Enter test scores"))
# # # #     scores.append(score)
# # # # print("Scores" , scores)
# # # # print("Highest" , max(scores))
# # # # print("Lowest" , min(scores))    
# # # # avg = sum(scores) / len(scores)
# # # # print("Average" , avg)

# # # # cart = []
# # # # for i in range(5):
# # # #     Ask = input("List five items after each press enter").capitalize()
# # # #     cart.append(Ask)
# # # # print (i + 1 , "." ,  cart)
# # # # removed = input("Which item will you like to remove an item").capitalize()
# # # # if removed in cart:
# # # #  cart.remove(removed)
# # # #  print("Updated List" , cart)
# # # # else:
# # # #     print("Not in cart")
# # # #     print(cart)


# # # # names = ["John", "Mary", "John", "David", "Mary", "Peter"]
# # # # unique_name = []
# # # # for name in names:
# # # #     if name not in unique_name:
# # # #         unique_name.append(name)
# # # # print(unique_name)        

# # # # fruits = ["apple", "banana", "cherry"]
# # # # print("banana" in fruits)
# # # # print("mango" in fruits)
# # # # if "mango" not in fruits:
# # # #     fruits.append(mango)

# # nums = [3, 2, 1, 4, 8]
# # print(sorted(nums))
# # # print(nums[-1])
# # # print(nums[::-1])
# # # nums.sort(reverse = True)
# # print(max(nums))
# # nums.insert(0, 19)
# # print(nums)
# # nums.remove(4)
# # print(nums)
# # print(nums.pop(0))
# # del nums[1]
# # print(nums)
# letters = ["a", "b", "a","c"]
# # print(letters.count("a"))
# # print(letters)
# # print(letters.index("a"))
# for i, value in enumerate(["a", "b", "a","c"]):
#     print(i, value)
# names = ["Tamba", "Sama"]
# ages = [25, 30]
# for name, age in zip(names, ages):
#     print(name,":", age)
    
# nums = [1, 2, 3, 4, 5]
# doubled = list(map(lambda x: x * 8, nums))
# print(doubled)

# evens = list(filter(lambda x: x % 2 == 0, nums))
# print(evens)


# # any([False, True, False])
# # all([True, True, True])

# scores = [56, 86, 73, 91, 68, 84]
# highest = scores[0]
# for i in scores:
#     if i > highest:
#         highest = i
# print(highest)

# cart = []
# for i in range(5):
#     names = input("Add a new item")
#     cart.append(names)
# print(cart)
# removed = input("name of item you will like to remove")
# cart.remove(removed)
# print(cart)

# student = ["John, Mary, David", "John", "Sarah", "Mary", "Peter"]
# uniqueStudent = []
# for name in student :
#     if name not in uniqueStudent:
#         uniqueStudent.append(name)
# print(uniqueStudent)


# numbers = [12, 45, 7, 89, 45, 23, 89, 12, 5]
# number = []
# for num in numbers:
#     if numbers.count(num) == 1:
#         number.append(num)
# print(number)
        

# products = ("Laptop", "Phone","Tablet","Monitor")
# print(products[0])
# print(products[-1])
# print(len(products))
# if "Phone" in products:
#     print("True")
# else:
#     print("False")
    
students = ("Donald", 20, "Software Engineering", 85)
name, age, course, score = students
print(name)

numbers = (10, 20, 10, 30, 40, 10, 50, 20)
print(numbers.count(10))
print(numbers.count(20))
print(numbers.index(30))
for num in numbers:
 if num == 100:
   print("True")
else:
    print("false")    
    