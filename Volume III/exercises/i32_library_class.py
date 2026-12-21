# I32 | Library management system


class Library:
    def __init__(self):
        self._books = {}

    def add(self, book_id):
        if book_id in self._books:
            return False

        self._books[book_id] = True
        return True

    def borrow(self, book_id):
        if not self.available(book_id):
            return False

        self._books[book_id] = False
        return True

    def return_book(self, book_id: str):
        if book_id not in self._books or self._books[book_id]:
            return False

        self._books[book_id] = True
        return True

    def available(self, book_id):
        return self._books.get(book_id, False)


def main():
    library = Library()

    print(f"Add: {library.add('B1')}")
    print(f"Borrow: {library.borrow('B1')}")
    print(f"Available: {library.available('B1')}")
    print(f"Return: {library.return_book('B1')}")
    print(f"Available: {library.available('B1')}")

if __name__ == "__main__":
    main()
