import flet as ft

from vistas import theme


# =========================
# CARD BASE
# =========================

def card(
    content,
    width=None,
    expand=False,
    padding=theme.SPACING_MD,
    bgcolor=None,
    border_color=None,
    on_click=None,
):
    return ft.Container(
        width=width,
        expand=expand,
        padding=padding,
        bgcolor=bgcolor or theme.CARD,
        border_radius=theme.RADIUS_LG,
        border=ft.border.Border(
            left=ft.border.BorderSide(1, border_color or theme.BORDER),
            top=ft.border.BorderSide(1, border_color or theme.BORDER),
            right=ft.border.BorderSide(1, border_color or theme.BORDER),
            bottom=ft.border.BorderSide(1, border_color or theme.BORDER),
        ),
        on_click=on_click,
        content=content,
    )


# =========================
# PILL / TAG
# =========================

def pill(
    text,
    bg=None,
    color=None,
):
    return ft.Container(
        padding=ft.Padding(
            left=theme.SPACING_SM,
            top=theme.SPACING_XS,
            right=theme.SPACING_SM,
            bottom=theme.SPACING_XS,
        ),
        border_radius=theme.RADIUS_PILL,
        bgcolor=bg or theme.PRIMARY,
        content=ft.Text(
            text,
            size=theme.FONT_SIZE_XS,
            weight=ft.FontWeight.W_600,
            color=color or theme.TEXT,
        ),
    )


# =========================
# SECTION HEADER
# =========================

def section_header(
    title,
    subtitle=None,
    trailing=None,
):
    left = ft.Column(
        [
            ft.Text(
                title,
                size=theme.FONT_SIZE_XL,
                weight=ft.FontWeight.BOLD,
                color=theme.TEXT,
            ),
            ft.Text(
                subtitle or "",
                size=theme.FONT_SIZE_SM,
                color=theme.TEXT_SECONDARY,
            ),
        ],
        spacing=theme.SPACING_XS,
        expand=True,
    )

    if trailing is None:
        return ft.Container(
            content=left,
            margin=ft.Margin(bottom=theme.SPACING_SM),
        )

    return ft.Container(
        margin=ft.Margin(bottom=theme.SPACING_SM),
        content=ft.Row(
            [
                left,
                trailing,
            ],
            alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
            vertical_alignment=ft.CrossAxisAlignment.CENTER,
        ),
    )


# =========================
# METRIC CARD
# =========================

def metric_card(
    title,
    value,
    subtitle,
    accent=None,
):
    return card(
        ft.Column(
            [
                ft.Text(
                    title,
                    size=theme.FONT_SIZE_SM,
                    color=theme.TEXT_SECONDARY,
                    weight=ft.FontWeight.W_600,
                ),
                ft.Row(
                    [
                        ft.Text(
                            str(value),
                            size=theme.FONT_SIZE_XXL,
                            weight=ft.FontWeight.BOLD,
                            color=theme.TEXT,
                        ),
                        ft.Container(
                            width=12,
                            height=12,
                            bgcolor=accent or theme.PRIMARY,
                            border_radius=theme.RADIUS_PILL,
                        ),
                    ],
                    alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
                ),
                ft.Text(
                    subtitle,
                    size=theme.FONT_SIZE_SM,
                    color=theme.TEXT_SECONDARY,
                ),
            ],
            spacing=theme.SPACING_XS,
        ),
        expand=True,
    )


# =========================
# TIMELINE ITEM
# =========================

def timeline_item(
    date_text,
    title,
    subtitle,
    body,
    status=None,
):
    chips = [pill(status)] if status else []

    return card(
        ft.Column(
            [
                ft.Row(
                    [
                        ft.Text(
                            date_text,
                            weight=ft.FontWeight.W_700,
                            color=theme.TEXT,
                        ),
                        *chips,
                    ],
                    alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
                ),
                ft.Text(
                    title,
                    size=theme.FONT_SIZE_MD,
                    weight=ft.FontWeight.W_600,
                    color=theme.TEXT,
                ),
                ft.Text(
                    subtitle,
                    size=theme.FONT_SIZE_SM,
                    color=theme.TEXT_SECONDARY,
                ),
                ft.Text(
                    body,
                    size=theme.FONT_SIZE_SM,
                    color=theme.TEXT,
                ),
            ],
            spacing=theme.SPACING_XS,
        ),
        padding=theme.SPACING_MD,
    )