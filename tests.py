from main import BooksCollector

# класс TestBooksCollector объединяет набор тестов, которыми мы покрываем наше приложение BooksCollector
# обязательно указывать префикс Test
class TestBooksCollector:

    # пример теста:
    # обязательно указывать префикс test_
    # дальше идет название метода, который тестируем add_new_book_
    # затем, что тестируем add_two_books - добавление двух книг
    def test_add_new_book_add_two_books(self):
        # создаем экземпляр (объект) класса BooksCollector
        collector = BooksCollector()

        # добавляем две книги
        collector.add_new_book('Гордость и предубеждение и зомби')
        collector.add_new_book('Что делать, если ваш кот хочет вас убить')

        # проверяем, что добавилось именно две
        # словарь books_rating, который нам возвращает метод get_books_rating, имеет длину 2
        assert len(collector.get_books_genre()) == 2

    def test_add_new_book_valid_name(self):
        collector = BooksCollector()
        book_name = "Короткий заголовок"
        collector.add_new_book(book_name)
        assert book_name in collector.get_books_genre()

    def test_add_new_book_duplicate_not_added(self):
        collector = BooksCollector()
        book_name = "Уникальная книга"
        collector.add_new_book(book_name)
        collector.add_new_book(book_name)
        assert len(collector.get_books_genre()) == 1

    def test_get_books_genre_returns_dict(self):
        collector = BooksCollector()
        result = collector.get_books_genre()
        assert isinstance(result, dict)

    def test_set_book_genre_valid_genre(self):
        collector = BooksCollector()
        book_name = "Фантастическая повесть"
        genre = "Фантастика"
        collector.add_new_book(book_name)
        collector.set_book_genre(book_name, genre)
        assert collector.get_book_genre(book_name) == genre

    def test_get_book_genre_existing_book(self):
        collector = BooksCollector()
        book_name = "Детектив века"
        genre = "Детективы"
        collector.add_new_book(book_name)
        collector.set_book_genre(book_name, genre)
        result = collector.get_book_genre(book_name)
        assert result == genre

    def test_get_books_with_specific_genre_returns_correct_list(self):
        collector = BooksCollector()
        books_fantasy = ["Книга 1", "Книга 2"]
        book_detective = "Детектив"

        for book in books_fantasy:
            collector.add_new_book(book)
            collector.set_book_genre(book, "Фантастика")

        collector.add_new_book(book_detective)
        collector.set_book_genre(book_detective, "Детективы")

        result = collector.get_books_with_specific_genre("Фантастика")
        assert result == books_fantasy

    def test_get_books_for_children_includes_child_genre(self):
        collector = BooksCollector()
        child_book = "Детская сказка"

        collector.add_new_book(child_book)
        collector.set_book_genre(child_book, "Мультфильмы")

        result = collector.get_books_for_children()
        assert child_book in result

    def test_get_books_for_children_excludes_adult_genre(self):
        collector = BooksCollector()
        adult_book = "Ужастик"

        collector.add_new_book(adult_book)
        collector.set_book_genre(adult_book, "Ужасы") 

        result = collector.get_books_for_children()
        assert adult_book not in result
      
    def test_add_book_in_favorites_success(self):
        collector = BooksCollector()
        book_name = "Любимая книга"
        collector.add_new_book(book_name)
        collector.add_book_in_favorites(book_name)
        assert book_name in collector.get_list_of_favorites_books()

    def test_add_book_in_favorites_duplicate_not_added(self):
        collector = BooksCollector()
        book_name = "Повторяющаяся книга"
        collector.add_new_book(book_name)
        collector.add_book_in_favorites(book_name)
        collector.add_book_in_favorites(book_name)
        assert len(collector.get_list_of_favorites_books()) == 1

    def test_delete_book_from_favorites_success(self):
        collector = BooksCollector()
        book_name = "Удаляемая книга"
        collector.add_new_book(book_name)
        collector.add_book_in_favorites(book_name)
        collector.delete_book_from_favorites(book_name)
        assert book_name not in collector.get_list_of_favorites_books()

    def test_get_list_of_favorites_books_returns_list(self):
        collector = BooksCollector()
        result = collector.get_list_of_favorites_books()
        assert isinstance(result, list)
   
