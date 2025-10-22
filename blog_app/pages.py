from .state import BlogState, CommentState
from .components import (
    login_form,
    signup_form,
    blog_card,
    comment_item
)
import reflex as rx


def auth_page() -> rx.Component:
    """Authentication page"""
    return rx.container(
        rx.center(
            rx.vstack(
                rx.heading("📝 Modern Blog", size="2xl"),
                rx.box(
                    rx.tabs(
                        rx.tabs_list(
                            rx.tab("Login"),
                            rx.tab("Sign Up"),
                        ),
                        rx.tab_panels(
                            rx.tab_panel(login_form()),
                            rx.tab_panel(signup_form()),
                        ),
                    ),
                    width="400px",
                    border="1px solid #e5e7eb",
                    padding="30px",
                ),
                spacing="6",
            ),
            min_height="100vh",
        ),
    )


def blog_list_page() -> rx.Component:
    """Blog list page"""
    return rx.vstack(
        rx.input(
            placeholder="Search blogs...",
            value=BlogState.search_query,
            on_change=BlogState.set_search_query,
            width="100%",
        ),
        rx.cond(
            BlogState.filtered_posts.length() > 0,
            rx.vstack(
                rx.foreach(BlogState.filtered_posts, blog_card),
                spacing="4",
            ),
            rx.center(
                rx.text("No blogs found"),
            ),
        ),
        spacing="4",
        width="100%",
    )


def blog_detail_page() -> rx.Component:
    """Blog detail page"""
    return rx.vstack(
        rx.button("← Back", on_click=BlogState.close_modals),
        rx.heading(BlogState.selected_post.title),
        rx.text(f"By {BlogState.selected_post.author.username}"),
        rx.divider(),
        rx.markdown(BlogState.selected_post.content),
        rx.divider(),
        rx.heading("Comments", size="md"),
        rx.text_area(
            placeholder="Add a comment...",
            value=CommentState.comment_content,
            on_change=CommentState.set_comment_content,
        ),
        rx.button(
            "Post Comment",
            on_click=lambda: CommentState.add_comment(BlogState.selected_post.id),
        ),
        rx.foreach(CommentState.comments, comment_item),
        spacing="4",
    )
