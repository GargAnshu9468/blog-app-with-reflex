import reflex as rx

config = rx.Config(
    app_name="blog_app",
    db_url="postgresql://postgres:postgres@localhost/blog_db",
    env=rx.Env.DEV,
    frontend_packages=["markdown"],
)
