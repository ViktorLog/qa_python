# qa_python

1. test_add_new_book_add_two_books(self) - проверка добавления двух книг.

1. test_add_new_book_valid_name — проверяет добавление книги с корректным названием (≤ 40 символов)

1. test_add_new_book_duplicate_not_added — проверяет, что одна и та же книга не может быть добавлена дважды.

1. test_get_books_genre_returns_dict — проверка, что метод возвращает словарь.

1. test_set_book_genre_valid_genre — проверка установки корректного жанра для книги, которая есть в словаре.

1. test_get_book_genre_existing_book - проверка получения жанра существующей книги

1. test_get_books_with_specific_genre_returns_correct_list — проверяет корректность выборки книг по заданному жанру.

1. test_get_books_for_children_includes_child_genre — проверяет, то книги с «детскими» жанрами (не входящими в genre_age_rating) попадают в результат.

1. test_get_books_for_children_excludes_adult_genre - проверяет, то книги с жанрами из списка genre_age_rating исключаются из результата.

1. test_add_book_in_favorites_success — проверка успешного добавления книги в избранное.

1. test_add_book_in_favorites_duplicate_not_added — проверка, что книга не добавляется в избранное повторно.

1. test_delete_book_from_favorites_success — проверяет удаление книги из списка избранного.

1. test_get_list_of_favorites_books_returns_list — гарантирует, что метод всегда возвращает список.