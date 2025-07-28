# module 7 - book collection
# student name: ridwan nur

# function to find a book by isbn
def find_book(books, isbn):
    for book in books:
        if book["isbn"] == isbn:
            return (book["title"], book["author"])
    return ()

# function to add a book
def add_book(books, title, author, genre, isbn, tags):
    if find_book(books, isbn) != ():
        print("isbn already exists")
        return books

    new_book = {
        "title": title,
        "author": author,
        "genre": genre,
        "isbn": isbn,
        "tags": set(tags)
    }

    books.append(new_book)
    return books

# function to search books with certain tags
def search_by_tags(books, tags):
    found = []
    for book in books:
        if set(tags).issubset(book["tags"]):
            found.append(book)
    return found

# testing the code
def test():
    collection = []

    # adding books
    collection = add_book(collection, "book one", "john doe", "fiction", "1", ("fun", "fast"))
    collection = add_book(collection, "book two", "jane smith", "adventure", "2", ("action", "fun"))
    collection = add_book(collection, "book one", "john doe", "fiction", "1", ("repeat",))  # should not add

    # search by tags
    print("\nbooks with tag 'fun':")
    results = search_by_tags(collection, {"fun"})
    for b in results:
        print(b["title"], "-", b["author"])

    # search by isbn
    print("\nsearching for isbn 2:")
    result = find_book(collection, "2")
    print(result)

    print("\nsearching for isbn 3 (not found):")
    result = find_book(collection, "3")
    print(result)

test()
