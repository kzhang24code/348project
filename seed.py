"""
Seed script to populate the database with sample data for demo purposes.
Run: python seed.py
"""
from app import app, db
from models import Author, Genre, Book

def seed():
    with app.app_context():
        # Clear existing data
        Book.query.delete()
        Author.query.delete()
        Genre.query.delete()
        db.session.commit()

        # --- Authors ---
        authors = [
            Author(name='George Orwell', birth_year=1903),
            Author(name='Jane Austen', birth_year=1775),
            Author(name='F. Scott Fitzgerald', birth_year=1896),
            Author(name='Harper Lee', birth_year=1926),
            Author(name='J.R.R. Tolkien', birth_year=1892),
            Author(name='Agatha Christie', birth_year=1890),
            Author(name='Isaac Asimov', birth_year=1920),
            Author(name='Mary Shelley', birth_year=1797),
        ]
        db.session.add_all(authors)
        db.session.commit()

        # --- Genres ---
        genres = [
            Genre(name='Fiction'),
            Genre(name='Science Fiction'),
            Genre(name='Mystery'),
            Genre(name='Romance'),
            Genre(name='Fantasy'),
            Genre(name='Classic'),
            Genre(name='Horror'),
        ]
        db.session.add_all(genres)
        db.session.commit()

        # Lookup helpers
        def author(name):
            return Author.query.filter_by(name=name).first()

        def genre(name):
            return Genre.query.filter_by(name=name).first()

        # --- Books ---
        books = [
            Book(title='1984', author_id=author('George Orwell').id,
                 genre_id=genre('Fiction').id, publication_year=1949, pages=328,
                 isbn='978-0451524935'),
            Book(title='Animal Farm', author_id=author('George Orwell').id,
                 genre_id=genre('Fiction').id, publication_year=1945, pages=112,
                 isbn='978-0451526342'),
            Book(title='Pride and Prejudice', author_id=author('Jane Austen').id,
                 genre_id=genre('Romance').id, publication_year=1813, pages=432,
                 isbn='978-0141439518'),
            Book(title='Sense and Sensibility', author_id=author('Jane Austen').id,
                 genre_id=genre('Romance').id, publication_year=1811, pages=409,
                 isbn='978-0141439662'),
            Book(title='The Great Gatsby', author_id=author('F. Scott Fitzgerald').id,
                 genre_id=genre('Classic').id, publication_year=1925, pages=180,
                 isbn='978-0743273565'),
            Book(title='To Kill a Mockingbird', author_id=author('Harper Lee').id,
                 genre_id=genre('Fiction').id, publication_year=1960, pages=281,
                 isbn='978-0061120084'),
            Book(title='The Hobbit', author_id=author('J.R.R. Tolkien').id,
                 genre_id=genre('Fantasy').id, publication_year=1937, pages=310,
                 isbn='978-0547928227'),
            Book(title='The Lord of the Rings', author_id=author('J.R.R. Tolkien').id,
                 genre_id=genre('Fantasy').id, publication_year=1954, pages=1178,
                 isbn='978-0544003415'),
            Book(title='Murder on the Orient Express', author_id=author('Agatha Christie').id,
                 genre_id=genre('Mystery').id, publication_year=1934, pages=256,
                 isbn='978-0062693662'),
            Book(title='And Then There Were None', author_id=author('Agatha Christie').id,
                 genre_id=genre('Mystery').id, publication_year=1939, pages=272,
                 isbn='978-0062073488'),
            Book(title='Foundation', author_id=author('Isaac Asimov').id,
                 genre_id=genre('Science Fiction').id, publication_year=1951, pages=244,
                 isbn='978-0553293357'),
            Book(title='I, Robot', author_id=author('Isaac Asimov').id,
                 genre_id=genre('Science Fiction').id, publication_year=1950, pages=224,
                 isbn='978-0553382563'),
            Book(title='Frankenstein', author_id=author('Mary Shelley').id,
                 genre_id=genre('Horror').id, publication_year=1818, pages=280,
                 isbn='978-0486282114'),
        ]
        db.session.add_all(books)
        db.session.commit()

        print(f'Seeded: {len(authors)} authors, {len(genres)} genres, {len(books)} books.')

if __name__ == '__main__':
    seed()
