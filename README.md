# 📝 Modern Blog Application

A full-featured blogging platform built with Reflex, PostgreSQL, and modern Python.

## Features

- 🔐 User Authentication (Sign Up / Login)
- 📝 Create, Read, Update, Delete (CRUD) Blog Posts
- 💬 Comment System
- 🔍 Search and Filter Posts
- 📝 Markdown Support
- 🏷️ Tag System
- 🎨 Modern, Responsive UI

## Prerequisites

- Python 3.9+
- PostgreSQL 12+
- Git

## Installation

1. Clone the repository
```bash
   git clone <repository_url>
   cd blog-app
```

2. Create virtual environment
```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
```

3. Install dependencies
```bash
   pip install -r requirements.txt
```

4. Setup PostgreSQL
```bash
   createdb blog_db
   psql -d blog_db -c "CREATE USER blog_user WITH PASSWORD 'password';"
```

5. Configure environment
```bash
   cp .env.example .env
   # Edit .env with your database credentials
```

6. Run database migrations
```bash
   reflex db init
   reflex db migrate
```

7. Start the application
```bash
   reflex run
```

8. Open browser
   Navigate to `http://localhost:3000`

## Project Structure

blog-app/
├── blog_app/
│   ├── __init__.py      # App Initialization
│   ├── blog_app.py      # Main application
│   ├── components.py    # UI components
│   ├── models.py        # Database models
│   ├── pages.py         # Pages
│   ├── state.py         # State management
│   └── utils.py         # Utilities
├── public/              # Static assets
│   ├── favicon.ico      # favicon icon
│   ├── images/          # images
├── .env                 # Environment variables
├── .gitignore           # Gitignore
├── README.md            # README
├── requirements.txt     # Dependencies
└── rxconfig.py          # Reflex config
└── setup.sh             # Setup

## Usage

### Create Account
1. Click "Sign Up"
2. Enter username, email, and password
3. Confirm password and submit

### Create Blog Post
1. Log in
2. Click "+ New Blog"
3. Fill in title, content, excerpt, and tags
4. Click "Create Post"

### Comment on Posts
1. Click "Read" on any post
2. Scroll to comments section
3. Enter your comment
4. Click "Post Comment"

### Manage Your Posts
- Edit your posts by clicking "Edit"
- Delete posts by clicking "Delete"
- Only you can edit your own posts

## API Documentation

### Authentication
- POST `/api/auth/register` - Register new user
- POST `/api/auth/login` - Login user
- POST `/api/auth/logout` - Logout user

### Blog Posts
- GET `/api/posts` - Get all posts
- POST `/api/posts` - Create new post
- GET `/api/posts/{id}` - Get specific post
- PUT `/api/posts/{id}` - Update post
- DELETE `/api/posts/{id}` - Delete post

### Comments
- GET `/api/posts/{id}/comments` - Get comments
- POST `/api/posts/{id}/comments` - Add comment
- DELETE `/api/comments/{id}` - Delete comment

## Technologies Used

- **Frontend**: Reflex UI Components
- **Backend**: Python with Reflex Framework
- **Database**: PostgreSQL
- **ORM**: SQLAlchemy
- **Security**: bcrypt, JWT
- **Markdown**: python-markdown

## Contributing

1. Fork the repository
2. Create your feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit changes (`git commit -m 'Add AmazingFeature'`)
4. Push to branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

## License

This project is licensed under MIT License - see LICENSE file for details.

## Support

For issues and questions, please open an issue on GitHub.
