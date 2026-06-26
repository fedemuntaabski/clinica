import flet as ft


_DARK_MODE = False


def set_dark_mode(enabled):
    global _DARK_MODE
    _DARK_MODE = bool(enabled)


def is_dark_mode():
    return _DARK_MODE


def palette():
    if _DARK_MODE:
        return {
            "page_bg": "#0B1220",
            "surface": "#111827",
            "surface_alt": "#0F172A",
            "surface_soft": "#1F2937",
            "text": "#E5E7EB",
            "muted": "#94A3B8",
            "subtle": "#CBD5E1",
            "border": "#334155",
        }
    return {
        "page_bg": "#F4F7FB",
        "surface": "#FFFFFF",
        "surface_alt": "#F8FAFC",
        "surface_soft": "#E8EEF8",
        "text": "#0F172A",
        "muted": "#64748B",
        "subtle": "#334155",
        "border": "#E3EAF2",
    }


def card(content, width=None, expand=False, padding=18, bgcolor="#FFFFFF", border_color="#E3EAF2", on_click=None):
    return ft.Container(
        width=width,
        expand=expand,
        padding=padding,
        bgcolor=bgcolor,
        border_radius=18,
        border=ft.border.Border(
            left=ft.border.BorderSide(1, border_color),
            top=ft.border.BorderSide(1, border_color),
            right=ft.border.BorderSide(1, border_color),
            bottom=ft.border.BorderSide(1, border_color),
        ),
        on_click=on_click,
        content=content,
    )


def pill(text, bg="#E8EEF8", color="#1E293B"):
    return ft.Container(
        padding=ft.Padding(left=10, top=5, right=10, bottom=5),
        border_radius=999,
        bgcolor=bg,
        content=ft.Text(text, size=11, weight=ft.FontWeight.W_600, color=color),
    )


def section_header(title, subtitle=None, trailing=None):
    theme = palette()
    left = ft.Column(
        [
            ft.Text(title, size=24, weight=ft.FontWeight.BOLD, color=theme["text"]),
            ft.Text(subtitle or "", size=12, color=theme["muted"]),
        ],
        spacing=2,
        expand=True,
    )
    if trailing is None:
        return ft.Container(content=left, margin=ft.Margin(bottom=8))
    return ft.Container(
        margin=ft.Margin(bottom=8),
        content=ft.Row([left, trailing], alignment=ft.MainAxisAlignment.SPACE_BETWEEN, vertical_alignment=ft.CrossAxisAlignment.CENTER),
    )


def metric_card(title, value, subtitle, accent="#2563EB"):
    return card(
        ft.Column(
            [
                ft.Text(title, size=12, color="#64748B", weight=ft.FontWeight.W_600),
                ft.Row(
                    [
                        ft.Text(str(value), size=30, weight=ft.FontWeight.BOLD, color="#0F172A"),
                        ft.Container(width=12, height=12, bgcolor=accent, border_radius=999),
                    ],
                    alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
                ),
                ft.Text(subtitle, size=12, color="#64748B"),
            ],
            spacing=6,
        ),
        expand=True,
        padding=18,
    )


def timeline_item(date_text, title, subtitle, body, status=None):
    chips = [pill(status)] if status else []
    return card(
        ft.Column(
            [
                ft.Row([ft.Text(date_text, weight=ft.FontWeight.W_700, color="#0F172A"), *chips], alignment=ft.MainAxisAlignment.SPACE_BETWEEN),
                ft.Text(title, size=13, weight=ft.FontWeight.W_600, color="#1E293B"),
                ft.Text(subtitle, size=11, color="#64748B"),
                ft.Text(body, size=12, color="#334155"),
            ],
            spacing=6,
        ),
        padding=14,
    )
