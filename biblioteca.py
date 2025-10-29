from typing import Generic, TypeVar, List, Iterator

# tipo genérico para el contenedor
T = TypeVar('T')

#contenedor genérico para libros
class Container(Generic[T]):
    def __init__(self, item: T):
        self.item = item

    def __repr__(self):
        return f"{self.item}"

#clase padre
class Book:
    def __init__(self, titulo: str, autor: str, year: int):
        self.titulo = titulo
        self.autor = autor
        self.year = year

    def __repr__(self):
        return f"📘 '{self.titulo}' de {self.autor} ({self.year})"

#colección de libros con iterador
#clase hija
class Library:
    def __init__(self):
        self.books: List[Container[Book]] = []

    def add_book(self, book: Book):
        self.books.append(Container(book))

    def __iter__(self) -> Iterator[Container[Book]]:
        return iter(self.books)

# ejemplo de uso
if __name__ == "__main__":
    library = Library()

    #agregamos libros a la biblioteca
    library.add_book(Book("Cien años de soledad", "Gabriel García Márquez", 1967))
    library.add_book(Book("1984", "George Orwell", 1949))
    library.add_book(Book("Don Quijote de la Mancha", "Miguel de Cervantes", 1605))

    print("📚 Libros en la biblioteca:")
    for container in library:
        print(" -", container)



