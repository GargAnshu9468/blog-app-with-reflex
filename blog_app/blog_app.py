from blog_app.state import AuthState, BlogState
from .components import (
    login_form,
    signup_form,
    blog_card,
    comment_item
)
import reflex as rx


def index() -> rx.Component:
    """Main page with conditional rendering"""
    return rx.cond(
        AuthState.is_authenticated,
        rx.container(
            rx.vstack(
                # Header
                rx.hstack(
                    rx.heading("📝 Modern Blog", size="xl", color="#1f2937"),
                    rx.spacer(),
                    rx.text(
                        f"Welcome, {AuthState.current_user.username}!",
                        color="#6b7280",
                    ),
                    rx.button(
                        "+ New Blog",
                        on_click=BlogState.open_create_modal,
                        size="md",
                        bg="#3b82f6",
                        color="white",
                        _hover={"bg": "#2563eb"},
                    ),
                    rx.button(
                        "Logout",
                        on_click=AuthState.logout,
                        size="md",
                        bg="#ef4444",
                        color="white",
                        _hover={"bg": "#dc2626"},
                    ),
                    width="100%",
                    padding="20px 0",
                    align_items="center",
                ),
                
                # Create Modal
                rx.cond(
                    BlogState.show_create_modal,
                    rx.dialog(
                        rx.dialog_content(
                            rx.dialog_header("Create New Blog Post"),
                            rx.dialog_body(blog_form("Create Post")),
                            rx.dialog_close_button(),
                        ),
                        is_open=BlogState.show_create_modal,
                    ),
                ),
                
                # Edit Modal
                rx.cond(
                    BlogState.is_editing,
                    rx.dialog(
                        rx.dialog_content(
                            rx.dialog_header("Edit Blog Post"),
                            rx.dialog_body(blog_form("Update Post", is_editing=True)),
                            rx.dialog_close_button(),
                        ),
                        is_open=BlogState.is_editing,
                    ),
                ),
                
                # Main Content
                rx.cond(
                    (BlogState.selected_post.id != "") & ~BlogState.is_editing,
                    blog_detail_view(),
                    blog_list_view(),
                ),
                
                spacing="6",
                width="100%",
                max_width="900px",
                margin="0 auto",
            ),
            padding="20px",
            background="#f9fafb",
            min_height="100vh",
            on_load=BlogState.load_posts,
        ),
        auth_page(),
    )


app = rx.App()
app.add_page(index, title="Modern Blog - Reflex")


if __name__ == "__main__":
    app.compile()
