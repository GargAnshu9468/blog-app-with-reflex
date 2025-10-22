from sqlalchemy import Column, Integer, ForeignKey
from datetime import datetime
import reflex as rx


class User(rx.Model, table=True):
    """User model for authentication"""
    username: str
    email: str
    password_hash: str
    created_at: datetime = datetime.now()

    # posts: list["BlogPost"] = rx.Relationship(back_populates="author")
    # comments: list["Comment"] = rx.Relationship(back_populates="author")


class BlogPost(rx.Model, table=True):
    """Blog post model"""
    title: str
    content: str
    excerpt: str
    author_id: int = Column(Integer, ForeignKey("user.id"))
    created_at: datetime = datetime.now()
    updated_at: datetime = datetime.now()
    tags: str  # JSON string

    # author: User = rx.Relationship(back_populates="posts")
    # comments: list["Comment"] = rx.Relationship(back_populates="post", cascade_delete=True)


class Comment(rx.Model, table=True):
    """Comment model for blog posts"""
    content: str
    author_id: int = Column(Integer, ForeignKey("user.id"))
    post_id: int = Column(Integer, ForeignKey("blog_post.id"))
    created_at: datetime = datetime.now()
    updated_at: datetime = datetime.now()

    # author: User = rx.Relationship(back_populates="comments")
    # post: BlogPost = rx.Relationship(back_populates="comments")
