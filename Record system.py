students = []

while True:
   print("1. Add Student")
   print("2. View Students")
   print("3.Search students")
   print("4.Delete students")
   print("5. Exit")

   choice = input("Enter choice: ")

   if choice == "1":
      name = input("Enter student name: ")
      students.append(name)
      print("Student Added Successfully")

   elif choice == "2":
      if len(students) == 0:
         print("There are no students")
      else:
         for student in students:
            print(student)

   elif choice =="3":
      search=input("Enter student name to search:")
      if search in students:
         print("Student found")
      else:
         print("student not found")

   elif choice =="4":
      delete_name=input("Enter name to delete:")
      if delete_name in students:
         students.remove(delete_name)
         print("Student deleted successfully")
      else:
         print("student not found")

   elif choice == "5":
      print("Thanks for using student record management system")
      break
   else:
      print("Invalid Choice")
 
