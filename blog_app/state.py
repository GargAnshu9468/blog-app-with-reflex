from .utils import hash_password, verify_password
from .models import User, BlogPost, Comment
from datetime import datetime
import reflex as rx


class AuthState(rx.State):
    """Authentication state management"""
    is_authenticated: bool = False
    current_user: User = None
    auth_tab: str = "login"
    login_username: str = ""
    login_password: str = ""
    signup_username: str = ""
    signup_email: str = ""
    signup_password: str = ""
    signup_confirm_password: str = ""
    auth_error: str = ""

    def register(self):
        """Register new user"""
        self.auth_error = ""
        
        if not self.signup_username or not self.signup_email or not self.signup_password:
            self.auth_error = "All fields are required"
            return
        
        if self.signup_password != self.signup_confirm_password:
            self.auth_error = "Passwords don't match"
            return
        
        if len(self.signup_password) < 6:
            self.auth_error = "Password must be at least 6 characters"
            return

        with rx.session() as session:
            existing_user = session.query(User).filter(
                User.username == self.signup_username
            ).first()
            
            if existing_user:
                self.auth_error = "Username already exists"
                return

            user = User(
                username=self.signup_username,
                email=self.signup_email,
                password_hash=hash_password(self.signup_password),
            )
            session.add(user)
            session.commit()
            
        self.current_user = user
        self.is_authenticated = True
        self.reset_auth_forms()

    def login(self):
        """Login user"""
        self.auth_error = ""
        
        if not self.login_username or not self.login_password:
            self.auth_error = "Username and password required"
            return

        with rx.session() as session:
            user = session.query(User).filter(
                User.username == self.login_username
            ).first()
            
            if not user or not verify_password(self.login_password, user.password_hash):
                self.auth_error = "Invalid username or password"
                return
            
            self.current_user = user
            self.is_authenticated = True
            self.reset_auth_forms()

    def logout(self):
        """Logout user"""
        self.current_user = None
        self.is_authenticated = False
        self.reset_auth_forms()

    def reset_auth_forms(self):
        """Clear auth forms"""
        self.login_username = ""
        self.login_password = ""
        self.signup_username = ""
        self.signup_email = ""
        self.signup_password = ""
        self.signup_confirm_password = ""


class BlogState(rx.State):
    """Blog post state management"""
    posts: list[BlogPost] = []
    selected_post: BlogPost = None
    is_editing: bool = False
    form_title: str = ""
    form_content: str = ""
    form_excerpt: str = ""
    form_tags: str = ""
    search_query: str = ""
    show_create_modal: bool = False

    def load_posts(self):
        """Load posts from database"""
        with rx.session() as session:
            self.posts = session.query(BlogPost).order_by(
                BlogPost.created_at.desc()
            ).all()

    def create_post(self):
        """Create new blog post"""
        if not self.form_title or not self.form_content or not AuthState.current_user:
            return

        with rx.session() as session:
            post = BlogPost(
                title=self.form_title,
                content=self.form_content,
                excerpt=self.form_excerpt or self.form_content[:100],
                author_id=AuthState.current_user.id,
                tags=self.form_tags,
                created_at=datetime.now(),
                updated_at=datetime.now(),
            )
            session.add(post)
            session.commit()
        
        self.load_posts()
        self.reset_form()
        self.show_create_modal = False

    def update_post(self):
        """Update existing blog post"""
        if not self.form_title or not self.form_content or not self.selected_post:
            return

        with rx.session() as session:
            post = session.query(BlogPost).filter(
                BlogPost.id == self.selected_post.id
            ).first()
            
            if post and post.author_id == AuthState.current_user.id:
                post.title = self.form_title
                post.content = self.form_content
                post.excerpt = self.form_excerpt or self.form_content[:100]
                post.tags = self.form_tags
                post.updated_at = datetime.now()
                session.commit()
                self.load_posts()
        
        self.is_editing = False
        self.reset_form()

    def delete_post(self, post_id: int):
        """Delete blog post"""
        with rx.session() as session:
            post = session.query(BlogPost).filter(
                BlogPost.id == post_id
            ).first()
            
            if post and post.author_id == AuthState.current_user.id:
                session.delete(post)
                session.commit()
        
        self.load_posts()
        self.selected_post = None

    def edit_post(self, post: BlogPost):
        """Load post for editing"""
        if post.author_id != AuthState.current_user.id:
            return
        
        self.selected_post = post
        self.form_title = post.title
        self.form_content = post.content
        self.form_excerpt = post.excerpt
        self.form_tags = post.tags
        self.is_editing = True

    def view_post(self, post: BlogPost):
        """View full post"""
        self.selected_post = post
        self.is_editing = False

    def reset_form(self):
        """Clear form fields"""
        self.form_title = ""
        self.form_content = ""
        self.form_excerpt = ""
        self.form_tags = ""

    def open_create_modal(self):
        """Open create modal"""
        self.reset_form()
        self.is_editing = False
        self.show_create_modal = True

    def close_modals(self):
        """Close all modals"""
        self.show_create_modal = False
        self.is_editing = False
        self.selected_post = None

    # @rx.cached_var
    def filtered_posts(self) -> list[BlogPost]:
        """Filter posts by search"""
        if not self.search_query:
            return self.posts
        
        query = self.search_query.lower()
        return [p for p in self.posts if query in p.title.lower() or query in p.content.lower()]


class CommentState(rx.State):
    """Comment state management"""
    comment_content: str = ""
    comments: list[Comment] = []
    comment_error: str = ""

    def load_comments(self, post_id: int):
        """Load comments for post"""
        with rx.session() as session:
            self.comments = session.query(Comment).filter(
                Comment.post_id == post_id
            ).order_by(Comment.created_at.desc()).all()

    def add_comment(self, post_id: int):
        """Add comment to post"""
        self.comment_error = ""
        
        if not self.comment_content.strip():
            self.comment_error = "Comment cannot be empty"
            return
        
        if not AuthState.current_user:
            self.comment_error = "You must be logged in"
            return

        with rx.session() as session:
            comment = Comment(
                content=self.comment_content,
                author_id=AuthState.current_user.id,
                post_id=post_id,
                created_at=datetime.now(),
            )
            session.add(comment)
            session.commit()
        
        self.comment_content = ""
        self.load_comments(post_id)

    def delete_comment(self, comment_id: int):
        """Delete comment"""
        with rx.session() as session:
            comment = session.query(Comment).filter(
                Comment.id == comment_id
            ).first()
            
            if comment and (comment.author_id == AuthState.current_user.id or 
                           BlogState.selected_post.author_id == AuthState.current_user.id):
                post_id = comment.post_id
                session.delete(comment)
                session.commit()
                self.load_comments(post_id)
