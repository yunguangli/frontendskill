import time

import flet as ft


# --------------------------------------------------------------------------- #
# Builders
# --------------------------------------------------------------------------- #

def card(
    content,
    *,
    height=None,
    expand=None,
    radius=24,
    bgcolor=None,
    gradient=None,
    shadow=None,
    border=None,
    padding=ft.Padding.all(20),
    ink=False,
    animate_scale=None,
    animate_opacity=None,
    on_click=None,
    transparent=True,
):
    """Base bento card constructed solely from ft.Container primitives."""
    return ft.Container(
        height=height,
        expand=expand,
        border_radius=ft.BorderRadius.all(radius),
        clip_behavior=ft.ClipBehavior.ANTI_ALIAS,
        bgcolor=bgcolor,
        gradient=gradient,
        shadow=shadow,
        border=border,
        padding=padding,
        ink=ink,
        animate_scale=animate_scale,
        animate_opacity=animate_opacity,
        on_click=on_click,
        content=content,
    )


def bento_border():
    """Crisp hairline border using native Colors tokens only."""
    return ft.Border.all(
        width=1,
        color=ft.Colors.with_opacity(0.08, ft.Colors.OUTLINE_VARIANT),
    )


def glow_shadow(color, blur=28, dy=10, opacity=0.35, spread=0):
    """Soft elevated shadow with an explicit offset, from native tokens."""
    return ft.BoxShadow(
        spread_radius=spread,
        blur_radius=blur,
        color=ft.Colors.with_opacity(opacity, color),
        offset=ft.Offset(0, dy),
    )


# --------------------------------------------------------------------------- #
# Reusable widgets
# --------------------------------------------------------------------------- #

def metric_row(icon, label, value, delta, *, up=True, color=ft.Colors.PRIMARY):
    """Compact KPI strip used inside bento cards."""
    return ft.Row(
        alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
        controls=[
            ft.Row(
                spacing=10,
                controls=[
                    ft.Container(
                        width=40,
                        height=40,
                        border_radius=ft.BorderRadius.all(12),
                        bgcolor=ft.Colors.with_opacity(0.12, color),
                        alignment=ft.Alignment.CENTER,
                        content=ft.Icon(icon, size=20, color=color),
                    ),
                    ft.Column(
                        spacing=2,
                        controls=[
                            ft.Text(label, size=12, color=ft.Colors.with_opacity(0.55, ft.Colors.ON_SURFACE)),
                            ft.Text(value, size=20, weight=ft.FontWeight.W_700, color=ft.Colors.ON_SURFACE),
                        ],
                    ),
                ],
            ),
            ft.Container(
                border_radius=ft.BorderRadius.all(8),
                bgcolor=ft.Colors.with_opacity(0.10, ft.Colors.PRIMARY if up else ft.Colors.ERROR),
                padding=ft.Padding.symmetric(horizontal=8, vertical=4),
                content=ft.Row(
                    spacing=3,
                    controls=[
                        ft.Icon(
                            ft.Icons.TRENDING_UP if up else ft.Icons.TRENDING_DOWN,
                            size=13,
                            color=ft.Colors.PRIMARY if up else ft.Colors.ERROR,
                        ),
                        ft.Text(
                            delta,
                            size=11,
                            weight=ft.FontWeight.W_600,
                            color=ft.Colors.PRIMARY if up else ft.Colors.ERROR,
                        ),
                    ],
                ),
            ),
        ],
    )


def sparkline_bars(values, bar_color=ft.Colors.PRIMARY, width=10):
    """Decorative bar chart built from nested Containers of varying heights."""
    bar_items = []
    for i, v in enumerate(values):
        bar_items.append(
            ft.Container(
                width=width,
                height=4 + v * 3,
                border_radius=ft.BorderRadius.all(3),
                gradient=ft.LinearGradient(
                    begin=ft.Alignment.BOTTOM_CENTER,
                    end=ft.Alignment.TOP_CENTER,
                    colors=[
                        ft.Colors.with_opacity(0.25, bar_color),
                        bar_color,
                    ],
                ),
            )
        )
    return ft.Row(
        spacing=6,
        vertical_alignment=ft.CrossAxisAlignment.END,
        alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
        controls=bar_items,
    )


# --------------------------------------------------------------------------- #
# Page
# --------------------------------------------------------------------------- #

def main(page: ft.Page):
    page.title = "Aura Analytics"
    page.theme_mode = ft.ThemeMode.DARK
    page.theme = ft.Theme(color_scheme_seed=ft.Colors.INDIGO)
    page.bgcolor = ft.Colors.BLACK
    page.horizontal_alignment = ft.CrossAxisAlignment.CENTER
    page.vertical_alignment = ft.MainAxisAlignment.CENTER
    page.padding = 0
    page.spacing = 0

    # ---- Interactive scale pulse (implicit animate_scale physics) ----
    def press_pulse(e, ctrl):
        ctrl.scale = 0.965
        ctrl.update()

        def release():
            time.sleep(0.12)
            ctrl.scale = 1.0
            ctrl.update()

        page.run_thread(release)

    # ---- Header -------------------------------------------------------- #
    header = ft.Container(
        padding=ft.Padding.only(left=24, right=24, top=12, bottom=16),
        content=ft.Column(
            spacing=8,
            controls=[
                ft.Row(
                    alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
                    controls=[
                        ft.Row(
                            spacing=10,
                            controls=[
                                ft.Container(
                                    width=44,
                                    height=44,
                                    border_radius=ft.BorderRadius.all(14),
                                    gradient=ft.LinearGradient(
                                        begin=ft.Alignment.TOP_LEFT,
                                        end=ft.Alignment.BOTTOM_RIGHT,
                                        colors=[
                                            ft.Colors.with_opacity(0.9, ft.Colors.PRIMARY),
                                            ft.Colors.with_opacity(0.6, ft.Colors.TERTIARY),
                                        ],
                                    ),
                                    alignment=ft.Alignment.CENTER,
                                    content=ft.Icon(ft.Icons.BOLT, size=22, color=ft.Colors.ON_PRIMARY),
                                ),
                                ft.Column(
                                    spacing=1,
                                    controls=[
                                        ft.Text("Control Room", size=18, weight=ft.FontWeight.W_700, color=ft.Colors.ON_SURFACE),
                                        ft.Text("Live analytics", size=12, color=ft.Colors.with_opacity(0.5, ft.Colors.ON_SURFACE)),
                                    ],
                                ),
                            ],
                        ),
                        ft.Row(
                            spacing=10,
                            controls=[
                                ft.Container(
                                    width=42,
                                    height=42,
                                    border_radius=ft.BorderRadius.all(14),
                                    bgcolor=ft.Colors.with_opacity(0.06, ft.Colors.ON_SURFACE),
                                    ink=True,
                                    on_click=lambda e: print("notifications"),
                                    alignment=ft.Alignment.CENTER,
                                    content=ft.Icon(ft.Icons.NOTIFICATIONS_NONE, size=20, color=ft.Colors.ON_SURFACE),
                                ),
                                ft.Container(
                                    width=42,
                                    height=42,
                                    border_radius=ft.BorderRadius.all(14),
                                    bgcolor=ft.Colors.with_opacity(0.06, ft.Colors.ON_SURFACE),
                                    ink=True,
                                    on_click=lambda e: print("menu"),
                                    alignment=ft.Alignment.CENTER,
                                    content=ft.Icon(ft.Icons.MENU, size=20, color=ft.Colors.ON_SURFACE),
                                ),
                            ],
                        ),
                    ],
                ),
            ],
        ),
    )

    # ---- Hero: clipped profile image + composition --------------------- #
    hero = ft.Container(
        height=208,
        margin=ft.Margin.only(left=20, right=20, top=4, bottom=4),
        border_radius=ft.BorderRadius.all(28),
        clip_behavior=ft.ClipBehavior.ANTI_ALIAS,
        border=bento_border(),
        shadow=glow_shadow(ft.Colors.PRIMARY, blur=40, dy=14, opacity=0.30),
        content=ft.Stack(
            clip_behavior=ft.ClipBehavior.ANTI_ALIAS,
            controls=[
                # background asset (clipped to parent radius)
                ft.Container(
                    expand=True,
                    image=ft.DecorationImage(
                        src="https://picsum.photos/seed/aurastudio/900/1200",
                        fit=ft.BoxFit.COVER,
                    ),
                ),
                # semi-transparent scrim for legibility
                ft.Container(
                    expand=True,
                    gradient=ft.LinearGradient(
                        begin=ft.Alignment.BOTTOM_CENTER,
                        end=ft.Alignment.TOP_CENTER,
                        colors=[
                            ft.Colors.with_opacity(0.82, ft.Colors.BLACK),
                            ft.Colors.with_opacity(0.05, ft.Colors.BLACK),
                        ],
                    ),
                ),
                # foreground copy stack
                ft.Container(
                    expand=True,
                    padding=ft.Padding.all(22),
                    alignment=ft.Alignment.BOTTOM_LEFT,
                    content=ft.Column(
                        spacing=6,
                        controls=[
                            ft.Container(
                                border_radius=ft.BorderRadius.all(10),
                                bgcolor=ft.Colors.with_opacity(0.22, ft.Colors.BLACK),
                                padding=ft.Padding.symmetric(horizontal=10, vertical=4),
                                content=ft.Row(
                                    spacing=6,
                                    controls=[
                                        ft.Container(
                                            width=8,
                                            height=8,
                                            border_radius=ft.BorderRadius.all(4),
                                            bgcolor=ft.Colors.TERTIARY,
                                        ),
                                        ft.Text(
                                            "Synced · 2s ago",
                                            size=11,
                                            weight=ft.FontWeight.W_600,
                                            color=ft.Colors.WHITE,
                                        ),
                                    ],
                                ),
                            ),
                            ft.Text(
                                "System performance",
                                size=22,
                                weight=ft.FontWeight.W_700,
                                color=ft.Colors.WHITE,
                            ),
                            ft.Text(
                                "All sensors nominal across 4 zones.",
                                size=13,
                                color=ft.Colors.with_opacity(0.72, ft.Colors.WHITE),
                            ),
                        ],
                    ),
                ),
            ],
        ),
        on_click=lambda e: print("open hero"),
    )

    # ---- KPI bento row ------------------------------------------------- #
    kpi_row = ft.Row(
        spacing=12,
        controls=[
            card(
                metric_row(
                    ft.Icons.PAID,
                    "Total revenue",
                    "$128.4K",
                    "+12.6%",
                    up=True,
                    color=ft.Colors.PRIMARY,
                ),
                expand=1,
                radius=22,
                bgcolor=ft.Colors.with_opacity(0.85, ft.Colors.SURFACE_CONTAINER_HIGH),
                border=bento_border(),
                shadow=glow_shadow(ft.Colors.BLACK, blur=18, dy=8, opacity=0.28),
            ),
            card(
                metric_row(
                    ft.Icons.BOLT,
                    "Power",
                    "86%",
                    "+4.2%",
                    up=True,
                    color=ft.Colors.TERTIARY,
                ),
                expand=1,
                radius=22,
                bgcolor=ft.Colors.with_opacity(0.85, ft.Colors.SURFACE_CONTAINER_HIGH),
                border=bento_border(),
                shadow=glow_shadow(ft.Colors.BLACK, blur=18, dy=8, opacity=0.28),
            ),
        ],
    )

    # ---- Analytics bento (asymmetric widths + chart) ------------------- #
    analytics_left = card(
        ft.Column(
            spacing=14,
            controls=[
                ft.Row(
                    alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
                    controls=[
                        ft.Column(
                            spacing=2,
                            controls=[
                                ft.Text(
                                    "Traffic",
                                    size=12,
                                    color=ft.Colors.with_opacity(0.55, ft.Colors.ON_SURFACE),
                                ),
                                ft.Text(
                                    "48.2K",
                                    size=26,
                                    weight=ft.FontWeight.W_700,
                                    color=ft.Colors.ON_SURFACE,
                                ),
                            ],
                        ),
                        ft.Icon(ft.Icons.SHOW_CHART, size=22, color=ft.Colors.PRIMARY),
                    ],
                ),
                sparkline_bars(
                    [10, 8, 14, 6, 16, 12, 20, 14, 18, 24, 16, 22],
                    bar_color=ft.Colors.PRIMARY,
                    width=12,
                ),
                ft.Text(
                    "↑ +18% vs last week",
                    size=12,
                    color=ft.Colors.PRIMARY,
                    weight=ft.FontWeight.W_600,
                ),
            ],
        ),
        expand=3,
        radius=24,
        bgcolor=ft.Colors.with_opacity(0.85, ft.Colors.SURFACE_CONTAINER_HIGH),
        border=bento_border(),
        shadow=glow_shadow(ft.Colors.PRIMARY, blur=26, dy=12, opacity=0.22),
    )

    metrics_column = ft.Column(
        spacing=12,
        expand=2,
        controls=[
            card(
                ft.Column(
                    spacing=4,
                    controls=[
                        ft.Text("Active", size=12, color=ft.Colors.with_opacity(0.55, ft.Colors.ON_SURFACE)),
                        ft.Text("1,284", size=24, weight=ft.FontWeight.W_700, color=ft.Colors.ON_SURFACE),
                        ft.Text("devices online", size=11, color=ft.Colors.with_opacity(0.5, ft.Colors.ON_SURFACE)),
                    ],
                ),
                expand=1,
                radius=20,
                bgcolor=ft.Colors.with_opacity(0.85, ft.Colors.SURFACE_CONTAINER_HIGHEST),
                border=bento_border(),
                shadow=glow_shadow(ft.Colors.BLACK, blur=16, dy=6, opacity=0.25),
            ),
            card(
                ft.Column(
                    spacing=4,
                    controls=[
                        ft.Text("Uptime", size=12, color=ft.Colors.with_opacity(0.55, ft.Colors.ON_SURFACE)),
                        ft.Text("99.98%", size=24, weight=ft.FontWeight.W_700, color=ft.Colors.ON_SURFACE),
                        ft.Text("last 30 days", size=11, color=ft.Colors.with_opacity(0.5, ft.Colors.ON_SURFACE)),
                    ],
                ),
                expand=1,
                radius=20,
                bgcolor=ft.Colors.with_opacity(0.85, ft.Colors.SURFACE_CONTAINER_HIGHEST),
                border=bento_border(),
                shadow=glow_shadow(ft.Colors.BLACK, blur=16, dy=6, opacity=0.25),
            ),
        ],
    )

    analytics_row = ft.Row(
        spacing=12,
        controls=[analytics_left, metrics_column],
    )

    # ---- Control toggles (interactive, ink + animate_scale) ------------ #
    def toggle(ctrl, icon, label, default=True):
        is_on = ft.Ref[bool]()
        is_on.value = default
        status_text = ft.Ref[ft.Text]()
        dot = ft.Ref[ft.Container]()

        def on_tap(e):
            is_on.value = not is_on.value
            if status_text.current:
                status_text.current.value = "On" if is_on.value else "Off"
                status_text.current.color = (
                    ft.Colors.PRIMARY if is_on.value else ft.Colors.with_opacity(0.5, ft.Colors.ON_SURFACE)
                )
            if dot.current:
                dot.current.bgcolor = ft.Colors.PRIMARY if is_on.value else ft.Colors.with_opacity(0.2, ft.Colors.ON_SURFACE)
            ctrl.current.update()
            press_pulse(e, ctrl.current)

        return ft.Container(
            ref=ctrl,
            expand=1,
            border_radius=ft.BorderRadius.all(20),
            bgcolor=ft.Colors.with_opacity(0.85, ft.Colors.SURFACE_CONTAINER_HIGH),
            border=bento_border(),
            shadow=glow_shadow(ft.Colors.BLACK, blur=16, dy=6, opacity=0.25),
            ink=True,
            animate_scale=200,
            on_click=on_tap,
            padding=ft.Padding.all(18),
            content=ft.Column(
                spacing=10,
                controls=[
                    ft.Row(
                        controls=[
                            ft.Container(
                                width=38,
                                height=38,
                                border_radius=ft.BorderRadius.all(12),
                                bgcolor=ft.Colors.with_opacity(0.12, ft.Colors.TERTIARY),
                                alignment=ft.Alignment.CENTER,
                                content=ft.Icon(icon, size=19, color=ft.Colors.TERTIARY),
                            ),
                            ft.Icon(ft.Icons.MORE_HORIZ, size=18, color=ft.Colors.with_opacity(0.35, ft.Colors.ON_SURFACE)),
                        ],
                        alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
                    ),
                    ft.Text(label, size=14, weight=ft.FontWeight.W_600, color=ft.Colors.ON_SURFACE),
                    ft.Row(
                        spacing=8,
                        controls=[
                            ft.Container(
                                ref=dot,
                                width=10,
                                height=10,
                                border_radius=ft.BorderRadius.all(5),
                                bgcolor=ft.Colors.PRIMARY if default else ft.Colors.with_opacity(0.2, ft.Colors.ON_SURFACE),
                            ),
                            ft.Text(
                                "On" if default else "Off",
                                ref=status_text,
                                size=12,
                                weight=ft.FontWeight.W_600,
                                color=ft.Colors.PRIMARY if default else ft.Colors.with_opacity(0.5, ft.Colors.ON_SURFACE),
                            ),
                        ],
                    ),
                ],
            ),
        )

    ctrl_it = ft.Ref[ft.Container]()
    ctrl_sec = ft.Ref[ft.Container]()

    toggles_row = ft.Row(
        spacing=12,
        controls=[
            toggle(ctrl_it, ft.Icons.SPEED, "Turbo mode"),
            toggle(ctrl_sec, ft.Icons.SHIELD, "Secure link", default=True),
        ],
    )

    # ---- Bottom nav ---------------------------------------------------- #
    def nav_item(icon, label, active=False):
        color = ft.Colors.PRIMARY if active else ft.Colors.with_opacity(0.38, ft.Colors.ON_SURFACE)
        return ft.Container(
            expand=1,
            ink=True,
            border_radius=ft.BorderRadius.all(16),
            alignment=ft.Alignment.CENTER,
            padding=ft.Padding.symmetric(vertical=8),
            content=ft.Column(
                spacing=3,
                horizontal_alignment=ft.CrossAxisAlignment.CENTER,
                controls=[
                    ft.Icon(icon, size=22, color=color),
                    ft.Text(
                        label,
                        size=10,
                        weight=ft.FontWeight.W_600 if active else ft.FontWeight.W_500,
                        color=color,
                    ),
                ],
            ),
        )

    bottom_nav = ft.Container(
        margin=ft.Margin.only(top=4),
        padding=ft.Padding.only(left=10, right=10, top=8, bottom=8),
        border_radius=ft.BorderRadius.only(top_left=26, top_right=26),
        bgcolor=ft.Colors.with_opacity(0.92, ft.Colors.SURFACE_CONTAINER_LOWEST),
        border=ft.Border(
            top=ft.BorderSide(1, ft.Colors.with_opacity(0.08, ft.Colors.OUTLINE_VARIANT)),
        ),
        shadow=glow_shadow(ft.Colors.BLACK, blur=30, dy=-8, opacity=0.35),
        content=ft.Row(
            controls=[
                nav_item(ft.Icons.DASHBOARD, "Home", active=True),
                nav_item(ft.Icons.SHOW_CHART, "Insights"),
                nav_item(ft.Icons.SETTINGS, "Controls"),
                nav_item(ft.Icons.PERSON, "Profile"),
            ]
        ),
    )

    # ---- Scrollable body ----------------------------------------------- #
    body = ft.Container(
        expand=True,
        content=ft.Column(
            expand=True,
            scroll=ft.ScrollMode.AUTO,
            spacing=0,
            controls=[
                header,
                hero,
                ft.Container(
                    margin=ft.Margin.only(left=20, right=20, top=4, bottom=4),
                    content=kpi_row,
                ),
                ft.Container(
                    margin=ft.Margin.only(left=20, right=20, top=4, bottom=4),
                    content=analytics_row,
                ),
                ft.Container(
                    margin=ft.Margin.only(left=20, right=20, top=4, bottom=6),
                    content=toggles_row,
                ),
                ft.Container(height=12),
            ],
        ),
    )

    # ---- Phone frame (mobile-style) ------------------------------------ #
    frame = ft.Container(
        width=412,
        expand=True,
        bgcolor=ft.Colors.SURFACE_CONTAINER_LOW,
        border=ft.Border.all(
            width=1,
            color=ft.Colors.with_opacity(0.06, ft.Colors.OUTLINE_VARIANT),
        ),
        shadow=glow_shadow(ft.Colors.PRIMARY, blur=80, dy=20, opacity=0.18, spread=6),
        content=ft.Column(
            spacing=0,
            controls=[
                body,
                bottom_nav,
            ],
        ),
    )

    page.add(
        ft.Container(
            expand=True,
            bgcolor=ft.Colors.BLACK,
            alignment=ft.Alignment.CENTER,
            content=frame,
        )
    )


if __name__ == "__main__":
    ft.run(main)
