import flet as ft

from vistas import theme
from vistas.agenda import agenda_view
from vistas.configuracion import configuracion_view
from vistas.dashboard import dashboard_view
from vistas.estadisticas import estadisticas_view
from vistas.historia_clinica import historia_clinica_view
from vistas.mock_data import create_state
from vistas.pacientes import pacientes_view


VIEWS = [
    dashboard_view,
    pacientes_view,
    agenda_view,
    estadisticas_view,
    historia_clinica_view,
    configuracion_view,
]


def main(page: ft.Page):
    page.title = "Cliniq Pro"

    page.window_width = 1480
    page.window_height = 940

    page.padding = 0
    page.spacing = 0

    # Tema fijo oscuro basado en theme.py
    page.theme_mode = ft.ThemeMode.DARK
    page.bgcolor = theme.PAGE_BG

    state = create_state()
    selected_view = 0

    content = ft.Container(
        expand=True,
        bgcolor=theme.SURFACE,
    )

    def render_view():
        current_view = VIEWS[selected_view]

        content.content = current_view(
            page,
            state,
            render_view,
        )

        page.update()

    def on_nav_change(e):
        nonlocal selected_view
        selected_view = e.control.selected_index
        render_view()

    rail = ft.NavigationRail(
        selected_index=selected_view,
        label_type=ft.NavigationRailLabelType.ALL,

        min_width=96,
        min_extended_width=220,

        group_alignment=-0.95,

        bgcolor=theme.SURFACE,

        use_indicator=True,
        indicator_color=theme.PRIMARY,

        unselected_label_text_style=ft.TextStyle(
            color=theme.TEXT_SECONDARY,
        ),

        selected_label_text_style=ft.TextStyle(
            color=theme.TEXT,
            weight=ft.FontWeight.W_600,
        ),

        on_change=on_nav_change,

        destinations=[
            ft.NavigationRailDestination(
                icon=ft.Icons.DASHBOARD_OUTLINED,
                selected_icon=ft.Icons.DASHBOARD,
                label="Dashboard",
            ),
            ft.NavigationRailDestination(
                icon=ft.Icons.PEOPLE_OUTLINED,
                selected_icon=ft.Icons.PEOPLE,
                label="Pacientes",
            ),
            ft.NavigationRailDestination(
                icon=ft.Icons.CALENDAR_MONTH_OUTLINED,
                selected_icon=ft.Icons.CALENDAR_MONTH,
                label="Agenda",
            ),
            ft.NavigationRailDestination(
                icon=ft.Icons.BAR_CHART_OUTLINED,
                selected_icon=ft.Icons.BAR_CHART,
                label="Estadísticas",
            ),
            ft.NavigationRailDestination(
                icon=ft.Icons.DESCRIPTION_OUTLINED,
                selected_icon=ft.Icons.DESCRIPTION,
                label="Historia",
            ),
            ft.NavigationRailDestination(
                icon=ft.Icons.SETTINGS_OUTLINED,
                selected_icon=ft.Icons.SETTINGS,
                label="Configuración",
            ),
        ],
    )

    page.add(
        ft.Row(
            [
                rail,
                ft.VerticalDivider(
                    width=1,
                    color=theme.BORDER_SOFT,
                ),
                content,
            ],
            expand=True,
            spacing=0,
        )
    )

    render_view()


if __name__ == "__main__":
    ft.run(main)