from .state import AuthState, BlogState, CommentState
from .models import BlogPost, Comment
import reflex as rx


def login_form() -> rx.Component:
    """Login form component"""
    return rx.vstack(
        rx.heading("Login", size="lg", color="#1f2937"),
        rx.input(
            placeholder="Username",
            value=AuthState.login_username,
            on_change=AuthState.set_login_username,
            width="100%",
            size="md",
        ),
        rx.input(
            placeholder="Password",
            type_="password",
            value=AuthState.login_password,
            on_change=AuthState.set_login_password,
            width="100%",
            size="md",
        ),
        rx.cond(
            AuthState.auth_error != "",
            rx.text(AuthState.auth_error, color="#ef4444"),
        ),
        rx.button(
            "Login",
            on_click=AuthState.login,
            width="100%",
        ),
        spacing="3",
        width="100%",
    )


def signup_form() -> rx.Component:
    """Signup form component"""
    return rx.vstack(
        rx.heading("Sign Up", size="lg", color="#1f2937"),
        rx.input(
            placeholder="Username",
            value=AuthState.signup_username,
            on_change=AuthState.set_signup_username,
            width="100%",
        ),
        rx.input(
            placeholder="Email",
            type_="email",
            value=AuthState.signup_email,
            on_change=AuthState.set_signup_email,
            width="100%",
        ),
        rx.input(
            placeholder="Password",
            type_="password",
            value=AuthState.signup_password,
            on_change=AuthState.set_signup_password,
            width="100%",
        ),
        rx.input(
            placeholder="Confirm Password",
            type_="password",
            value=AuthState.signup_confirm_password,
            on_change=AuthState.set_signup_confirm_password,
            width="100%",
        ),
        rx.cond(
            AuthState.auth_error != "",
            rx.text(AuthState.auth_error, color="#ef4444"),
        ),
        rx.button(
            "Sign Up",
            on_click=AuthState.register,
            width="100%",
        ),
        spacing="3",
        width="100%",
    )


def blog_card(post: BlogPost) -> rx.Component:
    """Blog post card component"""
    return rx.box(
        rx.vstack(
            rx.heading(post.title, size="md"),
            rx.text(post.excerpt),
            rx.hstack(
                rx.text(f"By {post.author.username}", font_size="12px"),
                rx.text(post.created_at.strftime("%Y-%m-%d"), font_size="12px"),
            ),
            rx.hstack(
                rx.button("Read", on_click=lambda: [BlogState.view_post(post), CommentState.load_comments(post.id)]),
                rx.cond(
                    AuthState.current_user.id == post.author_id,
                    rx.button("Edit", on_click=lambda: BlogState.edit_post(post)),
                ),
                rx.cond(
                    AuthState.current_user.id == post.author_id,
                    rx.button("Delete", on_click=lambda: BlogState.delete_post(post.id)),
                ),
            ),
            spacing="3",
        ),
        padding="20px",
        border="1px solid #e5e7eb",
        border_radius="8px",
    )


def comment_item(comment: Comment) -> rx.Component:
    """Comment item component"""
    return rx.box(
        rx.vstack(
            rx.hstack(
                rx.text(comment.author.username, font_weight="bold"),
                rx.text(comment.created_at.strftime("%Y-%m-%d %H:%M"), font_size="12px"),
            ),
            rx.text(comment.content),
            rx.cond(
                (AuthState.current_user.id == comment.author_id) | 
                (AuthState.current_user.id == BlogState.selected_post.author_id),
                rx.button(
                    "Delete",
                    on_click=lambda: CommentState.delete_comment(comment.id),
                    size="xs",
                ),
            ),
            spacing="2",
        ),
        border_left="3px solid #3b82f6",
        padding="15px",
    )
