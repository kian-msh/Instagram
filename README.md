# Mini Instagram

A small Instagram clone built with Django. Users can register, set up a profile (bio + picture), post photos, like, comment, follow each other, and search for people.

## Features

- Register / login / logout
- Profile with bio, picture, first/last name
- Create, edit, delete posts
- Like posts
- Comment on posts (owner can edit/delete their comment, post owner can delete any comment)
- Follow / unfollow users
- Explore page with user search
- Feed of all posts

## Setup

1. Create a virtual environment (Python 3.12 or 3.13, not 3.14):
```
python -m venv venv
venv\Scripts\activate      # Windows
source venv/bin/activate   # macOS/Linux
```

2. Install dependencies:
```
pip install -r requirements.txt
```

3. Run migrations:
```
python manage.py makemigrations
python manage.py migrate
```

4. Run the server:
```
python manage.py runserver
```

Then open `http://127.0.0.1:8000/`.

## Notes

- Requires Pillow for image uploads (`pip install pillow`), already in requirements.txt.
- Media files (post/profile pictures) only work locally while `DEBUG = True`.