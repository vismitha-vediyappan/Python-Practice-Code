#MiniProject
class book:
    def __init__(self,book_id,title,author,available = True):
        self.book_id = book_id
        self.title = title
        self.author = author
        self.available = available

    def display_details (self):
        print("Book ID:",self.book_id)
        print("Title:",self.title)
        print("Author:",self.author)
        print("Availability:",self.available)

class member:
    def __init__(self,member_id,name):
        self.member_id = member_id
        self.name = name
        self.borrowed_books = []

    def display_details(self):
            print("Member ID:",self.member_id)
            print("Member Name:",self.name)
            print("Borrowed Books:",self.borrowed_books)


class library ():
    def __init__(self):
        self.books = []
        self.author = []
        self.members = []

    def add_book(self,book):
        for i in self.books:
            if i.book_id == book.book_id:
                print("book id already exists")
                return

        self.books.append(book)
        print("book added sucessfully")

    def display_books(self):
        for i in self.books:
            i.display_details()

    def search_book(self,title):
        found = False
        for i in self.books:
            if i.title == title:
                i.display_details()
                found = True
        if not found:
            print("book not found")

    def register_members(self,members):
        self.members.append(members)

    def display_members(self):
        for i in self.members:
            i.display_details()

    def borrowed_book(self,member_id,book_id):
        member_found = None
        book_found = None

        for i in self.members:
            if i.member_id == member_id:
                member_found = i
                break
        if member_found is None:
            print("member not found")
            return


        for i in self.books:
            if i.book_id == book_id:
                book_found = i
                break
        if book_found is None:
            print("book not found")
            return

        if book_found.available:
            member_found.borrowed_books.append(book_found)
            book_found.available = False
            print("book borrowed sucessfully")
        else:
            print("book not available")

    def return_book(self,member_id,book_id):
        member_found = None
        book_found = None

        #find the member
        for i in self.members:
            if i.member_id == member_id:
                member_found =i
                break
        if member_found is None:
            print("member not found")
            return

        # find the book in the members borrowed books
        for i in member_found.borrowed_books:
            if i.book_id == book_id:
                book_found = i
                break
        if book_found is None:
            print("This member has not borrowed this book")
            return

        #return the book
        member_found.borrowed_books.remove(book_found)
        book_found.available = True
        print("book returned sucessfully")

    def display_borrowed_books(self):
        for i in self.members:
            for j in i.borrowed_books:
                j.display_details()

    def check_availability(self,book_id):
        found = False

        for i in self.books:
            if i.book_id == book_id:
                found =True
                if i.available:
                    print("book is available")
                else:
                    print("book is not available")
        if not found:
            print("book not found")


#outputs
book1 = book(101,"pythonbasic","john")
book2 = book(102,"sql basics","arun")
book3 = book(101,"python","v")
member1 = member(1,"vismitha")
member2 = member(2,"jk")
l = library()
l.add_book(book1)
l.add_book(book2)
l.add_book(book3)
l.display_books()
l.search_book("pythonbasic")
l.search_book("java")
l.register_members(member1)
l.register_members(member2)
l.display_members()
l.borrowed_book(1, 101)
l.return_book(2,101)
l.display_borrowed_books()
l.check_availability(102)


