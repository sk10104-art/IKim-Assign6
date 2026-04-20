PRAGMA foreign_keys = ON;

INSERT INTO category (categoryId, categoryName, categoryImage) VALUES
(1, 'Biographies', 'biographies-category.jpg'),
(2, 'Learn to Play', 'learn-to-play-category.jpg'),
(3, 'Music Theory', 'music-theory-category.jpg'),
(4, 'Scores and Collections', 'scores-and-collections-category.jpg');

INSERT INTO book (bookId, categoryId, title, author, isbn, price, image, readNow) VALUES
-- Category 1: Biographies
(1, 1, 'Beethoven: Anguish and Triumph', 'Jan Swafford', '9780618054749', 24.99, 'beethoven.gif', 1),
(2, 1, 'Lady Gaga: Applause', 'Annie Zaleski', '9781250203564', 19.99, 'gaga.jpg', 0),
(3, 1, 'Duke: A Life of Duke Ellington', 'Terry Teachout', '9781594036682', 21.99, 'ellington.jpg', 0),
(4, 1, 'Clapton: The Autobiography', 'Eric Clapton', '9780767920551', 18.99, 'clapton.jpg', 0),
-- Category 2: Learn to Play
(5, 2, 'Hal Leonard Guitar Method Book 1', 'Will Schmid', '9780793523054', 14.99, 'guitar.jpg', 1),
(6, 2, 'Alfred''s Basic Adult Piano Course', 'Willard A. Palmer', '9780882846163', 16.99, 'piano.jpg', 1),
(9, 2, 'Total Rock Guitar', 'Troy Stetina', '9780634015656', 19.95, 'rock-guitar.jpg', 0),
-- Category 3: Music Theory
(7, 3, 'Music Theory for Dummies', 'Michael Pilhofer', '9781119575528', 22.99, 'theory.jpg', 1),
(10, 3, 'The AB Guide to Music Theory', 'Eric Taylor', '9781854724465', 12.50, 'ab-guide.jpg', 0),
(11, 3, 'Harmony and Voice Leading', 'Edward Aldwell', '9780495189756', 85.00, 'harmony.jpg', 0),
-- Category 4: Scores and Collections
(8, 4, 'The Real Book: Volume I (C Edition)', 'Hal Leonard Corp.', '9780634060380', 39.99, 'scores.jpg', 0),
(12, 4, 'The New Real Book Vol 1', 'Sher Music', '9780961470142', 42.00, 'new-real-book.jpg', 1),
(13, 4, 'Bach: The Well-Tempered Clavier', 'J.S. Bach', '9781423425557', 24.99, 'bach.jpg', 0);
