import sqlite3
conn = sqlite3.connect('database.db')
cursor = conn.cursor()
cursor.execute('''
CREATE TABLE IF NOT EXISTS books (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    title TEXT,
    author TEXT NOT NULL
               ) 
''')
conn.commit()
while True:
    print('Виберіть дію')
    print('1.Додати книгу')
    print('2.Видалити книгу')
    print('3.Показати весь список книг')
    print('4.Завершити програму')
    choise = int(input('Виберіть дію '))
    if choise == 1:
        title =input('Введіть назву книги')
        author = input('Введіть автора книги')
        cursor.execute('INSERT INTO books (title,author) VALUES(?,?)',(title,author,))
        conn.commit()
        print('Книгу додано')
    elif choise == 2:
        book_id = input('Введіть номер книги')
        cursor.execute('DELETE FROM books WHERE id = ?',(book_id,))
        conn.commit()
        print('Книгу видалено')
    elif choise == 3:
        cursor.execute('SELECT * FROM books')
        all_books = cursor.fetchall()
        print('Усі книги: ')
        for book in all_books:
            print(f'Номер книги:{book[0]} , назва:{book[1]} , автор:{book[2]}')
        conn.commit()
    elif choise == 4:
        break
conn.close()