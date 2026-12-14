CREATE TABLE books (id INTEGER PRIMARY KEY, title TEXT NOT NULL);
CREATE TABLE loans (id INTEGER PRIMARY KEY, book_id INTEGER NOT NULL REFERENCES books (id));

INSERT INTO books VALUES (1, 'Algorithms'), (2, 'Databases'), (3, 'Networks');
INSERT INTO loans VALUES (1, 1), (2, 1), (3, 2);

SELECT books.title, COUNT(loans.id) AS loan_count
FROM books
LEFT JOIN loans ON loans.book_id = books.id
GROUP BY books.id, books.title
ORDER BY loan_count DESC, books.title;
