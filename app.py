from flask import Flask, render_template, request, redirect, url_for, flash
from models import db, Author, Genre, Book
from sqlalchemy import func

import os

app = Flask(__name__)
if os.environ.get('GAE_ENV') == 'standard':
    app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:////tmp/library.db'
else:
    app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///library.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
app.config['SECRET_KEY'] = 'cs348-project-secret-key'

db.init_app(app)

# Create tables on first run
with app.app_context():
    db.create_all()

# ============================================================
# HOME
# ============================================================
@app.route('/')
def index():
    return render_template('index.html')

# ============================================================
# BOOKS — Requirement 1: CRUD (Insert, Update, Delete)
# ============================================================

@app.route('/books')
def books_list():
    books = Book.query.join(Author).join(Genre).order_by(Book.title).all()
    return render_template('books.html', books=books)

@app.route('/books/add', methods=['GET', 'POST'])
def book_add():
    if request.method == 'POST':
        title = request.form['title']
        author_id = request.form['author_id']
        genre_id = request.form['genre_id']
        publication_year = request.form.get('publication_year') or None
        pages = request.form.get('pages') or None
        isbn = request.form.get('isbn') or None

        # Convert to int where needed
        if publication_year:
            publication_year = int(publication_year)
        if pages:
            pages = int(pages)

        book = Book(
            title=title,
            author_id=int(author_id),
            genre_id=int(genre_id),
            publication_year=publication_year,
            pages=pages,
            isbn=isbn if isbn else None
        )
        try:
            db.session.add(book)
            db.session.commit()
            flash('Book added successfully!', 'success')
        except Exception as e:
            db.session.rollback()
            flash('Error adding book.', 'error')
        return redirect(url_for('books_list'))

    # GET — Dynamic UI: dropdowns populated from DB
    authors = Author.query.order_by(Author.name).all()
    genres = Genre.query.order_by(Genre.name).all()
    return render_template('book_form.html', book=None, authors=authors, genres=genres)

@app.route('/books/edit/<int:id>', methods=['GET', 'POST'])
def book_edit(id):
    book = Book.query.get_or_404(id)

    if request.method == 'POST':
        book.title = request.form['title']
        book.author_id = int(request.form['author_id'])
        book.genre_id = int(request.form['genre_id'])

        publication_year = request.form.get('publication_year') or None
        pages = request.form.get('pages') or None
        isbn = request.form.get('isbn') or None

        book.publication_year = int(publication_year) if publication_year else None
        book.pages = int(pages) if pages else None
        book.isbn = isbn if isbn else None

        try:
            db.session.commit()
            flash('Book updated successfully!', 'success')
        except Exception as e:
            db.session.rollback()
            flash('Error updating book.', 'error')
        return redirect(url_for('books_list'))

    # GET — Dynamic UI: dropdowns populated from DB
    authors = Author.query.order_by(Author.name).all()
    genres = Genre.query.order_by(Genre.name).all()
    return render_template('book_form.html', book=book, authors=authors, genres=genres)

@app.route('/books/delete/<int:id>', methods=['POST'])
def book_delete(id):
    book = Book.query.get_or_404(id)
    try:
        db.session.delete(book)
        db.session.commit()
        flash('Book deleted.', 'info')
    except Exception as e:
        db.session.rollback()
        flash('Error deleting book.', 'error')
    return redirect(url_for('books_list'))

# ============================================================
# AUTHORS — Supporting CRUD
# ============================================================

@app.route('/authors')
def authors_list():
    authors = Author.query.order_by(Author.name).all()
    return render_template('authors.html', authors=authors)

@app.route('/authors/add', methods=['GET', 'POST'])
def author_add():
    if request.method == 'POST':
        name = request.form['name']
        birth_year = request.form.get('birth_year') or None
        if birth_year:
            birth_year = int(birth_year)
        author = Author(name=name, birth_year=birth_year)
        try:
            db.session.add(author)
            db.session.commit()
            flash('Author added successfully!', 'success')
        except Exception as e:
            db.session.rollback()
            flash('Error adding author.', 'error')
        return redirect(url_for('authors_list'))
    return render_template('author_form.html', author=None)

@app.route('/authors/edit/<int:id>', methods=['GET', 'POST'])
def author_edit(id):
    author = Author.query.get_or_404(id)
    if request.method == 'POST':
        author.name = request.form['name']
        birth_year = request.form.get('birth_year') or None
        author.birth_year = int(birth_year) if birth_year else None
        try:
            db.session.commit()
            flash('Author updated successfully!', 'success')
        except Exception as e:
            db.session.rollback()
            flash('Error updating author.', 'error')
        return redirect(url_for('authors_list'))
    return render_template('author_form.html', author=author)

@app.route('/authors/delete/<int:id>', methods=['POST'])
def author_delete(id):
    author = Author.query.get_or_404(id)
    try:
        # Delete all books by this author first
        Book.query.filter_by(author_id=id).delete()
        db.session.delete(author)
        db.session.commit()
        flash('Author and their books deleted.', 'info')
    except Exception as e:
        db.session.rollback()
        flash('Error deleting author.', 'error')
    return redirect(url_for('authors_list'))

# ============================================================
# GENRES — Supporting CRUD
# ============================================================

@app.route('/genres')
def genres_list():
    genres = Genre.query.order_by(Genre.name).all()
    return render_template('genres.html', genres=genres)

@app.route('/genres/add', methods=['GET', 'POST'])
def genre_add():
    if request.method == 'POST':
        name = request.form['name']
        genre = Genre(name=name)
        try:
            db.session.add(genre)
            db.session.commit()
            flash('Genre added successfully!', 'success')
        except Exception as e:
            db.session.rollback()
            flash('Error adding genre.', 'error')
        return redirect(url_for('genres_list'))
    return render_template('genre_form.html')

@app.route('/genres/delete/<int:id>', methods=['POST'])
def genre_delete(id):
    genre = Genre.query.get_or_404(id)
    try:
        # Delete all books in this genre first
        Book.query.filter_by(genre_id=id).delete()
        db.session.delete(genre)
        db.session.commit()
        flash('Genre and its books deleted.', 'info')
    except Exception as e:
        db.session.rollback()
        flash('Error deleting genre.', 'error')
    return redirect(url_for('genres_list'))

# ============================================================
# REPORT — Requirement 2: Filtered Report with Statistics
# ============================================================

@app.route('/report')
def report():
    # Dynamic UI: dropdowns populated from DB
    authors = Author.query.order_by(Author.name).all()
    genres = Genre.query.order_by(Genre.name).all()

    # Get filter values
    selected_genre = request.args.get('genre_id', '')
    selected_author = request.args.get('author_id', '')
    selected_year_min = request.args.get('year_min', '')
    selected_year_max = request.args.get('year_max', '')

    # Build query with filters
    query = Book.query.join(Author).join(Genre)

    if selected_genre:
        query = query.filter(Book.genre_id == int(selected_genre))
    if selected_author:
        query = query.filter(Book.author_id == int(selected_author))
    if selected_year_min:
        query = query.filter(Book.publication_year >= int(selected_year_min))
    if selected_year_max:
        query = query.filter(Book.publication_year <= int(selected_year_max))

    books = query.order_by(Book.title).all()

    # Calculate statistics
    if books:
        total_books = len(books)
        pages_list = [b.pages for b in books if b.pages is not None]
        years_list = [b.publication_year for b in books if b.publication_year is not None]
        avg_pages = round(sum(pages_list) / len(pages_list)) if pages_list else 0
        min_year = min(years_list) if years_list else None
        max_year = max(years_list) if years_list else None
    else:
        total_books = 0
        avg_pages = 0
        min_year = None
        max_year = None

    stats = {
        'total_books': total_books,
        'avg_pages': avg_pages,
        'min_year': min_year,
        'max_year': max_year
    }

    return render_template('report.html',
                           books=books,
                           genres=genres,
                           authors=authors,
                           stats=stats,
                           selected_genre=selected_genre,
                           selected_author=selected_author,
                           selected_year_min=selected_year_min,
                           selected_year_max=selected_year_max)

# ============================================================
if __name__ == '__main__':
    app.run(debug=True, port=8080)
