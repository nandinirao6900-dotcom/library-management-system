import json
import os
FILE_NAME  = "library.json"
def load_books():
    try:
        with open(FILE_NAME, "r") as f:
            return json.load(f)
    except (FileNotFoundError, json.JSONDecodeError):
        return []
def save_books(books):
    with open(FILE_NAME, "w") as f :
       json.dump(books, f, indent = 4)
books = load_books()
while True:
   print("---WELCOME TO LIBRARY MANAGEMENT SYSTEM---")
   print("1.Add a book")
   print("2.View all books") 
   print("3.Search a book")   
   print("4.Issue a book")
   print("5.return a book")
   print("6.Exit") 
   try:
    choice = int(input("ENTER YOUR CHOICE(1,2,3,4,5,6) = "))
   except ValueError:
    print("Please enter a valid number.")
    continue
   if choice == 1:
    title = input("enter the title name = ")

    exists = False

    for book in books:
        if book["title"] == title:
            exists = True
            break

    if exists:
        print("book already exists !!!")
    else:
        author = input("enter the author's name = ")

        books.append({
            "title": title,
            "author": author,
            "issued": False
        })

        save_books(books)
        print("books added successfully !!")
   elif (choice == 2):
      if len(books)  == 0 :
         print("no books found !!!")
      else:
         print("the books are :")
         for i, book in enumerate(books, start = 1):
            print(i , book["title"], "by", book["author"], "issued" , "yes" if book["issued"] else "no") 
   elif(choice ==  3 ):
            title = input("enter the title name = ")
            found = False 
            for book in books:
               if book["title"] == title:
                  found = True
                  
                  if found:
                   print("book is found!!!")
                  if book["issued"]:
                    print("the book is currently issued")
                  else:
                        print("the book is available")
                        break  
            if not found:
                  print("the book is not found !!")
   elif(choice == 4):
      title = input("enter the title of the book you want to issue =  ")
      found = False 
      for book in books:
         if book["title"] == title:
            found = True
            break
      if found:
         if book["issued"]:
            print("the book is currently issued")       
         else:
               book["issued"] = True 
               save_books(books)
               print("book issued successfully !!!") 
      else:
            print("the book is not found !!!")  
   elif(choice == 5):
      title = input("enter the title of the book you want to return = ")
      found = False 
      for book in books:
         if book["title"] == title:
            found = True
            break
      if found:
         
            if not book["issued"]:
               print("the book is not currently issued")       
            else:
               book["issued"] = False 
               save_books(books)
               print("book returned successfully !!!") 
      else:
            print("the book is not found !!!")  
   elif(choice == 6):
         print("THANK YOU FOR USING THE LIBRARY MANAGEMENT SYSTEM !!!")
         break
    
                  

    

       
    