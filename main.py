from library.library import Library

def main():
    library = Library("city Library")
    
    while True:
        print("\n-- library menu---")
        print("1. add book")
        print("2. list books")
        print("3. search books")
        print("4. add member")
        print("5. list members")
        print("6. borrow book")
        print("7. return book")
        print("0. exit")
        
        choice = input("enter choice:").strip()
        
        if choice == "1":
            book_id= int(input("book id:"))
            title = input("tile:")
            author = input("author:")
            qty= int(input("quantity:"))
            library.add_book(book_id,title,author,qty)
            print("Book added successfully.")
            
            
            
        elif choice =="2":
            for book in library.list_books():
                print(book)
                
        elif choice == "3":
            q = input("serach title:")
            results = library.search_books(q)
            for book in results:
                print(book)
                
        elif choice =="4":
            member_id=int(input("member id:"))
            name = input("name:")
            library.add_member(member_id,name)
            
        elif choice=="5":
            for member in library.list_members():
                print(member)
                
        elif choice=="6":
            member_id=int(input("member id:"))
            book_id=int(input("book_id:"))
            if library.borrow_book(member_id,book_id):
                print("borrowed succesfully")
            else:
                print("borrow fail")
                
        elif choice=="7":
            member_id=int(input("member_id:"))
            book_id=int(input("book_id"))
            if library.return_book(member_id,book_id):
                print("return succesfully")
            else:
                print("return fail")
                
        elif choice=="0":
            break
        
        else:
            print("invalid choice")
            
if __name__ =="__main__":
    main()
            