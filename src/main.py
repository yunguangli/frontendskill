import flet as ft


def main(page: ft.Page):
    page.theme_mode = ft.ThemeMode.LIGHT
    page.theme = ft.Theme(color_scheme_seed=ft.Colors.SURFACE)
    page.padding = 0
    page.spacing = 0

    # --- Data ---
    products = [
        {"name": "Ceramic Vase", "price": "$89", "img": "https://picsum.photos/seed/vase/400/500"},
        {"name": "Linen Throw", "price": "$124", "img": "https://picsum.photos/seed/throw/400/500"},
        {"name": "Oak Sideboard", "price": "$1,200", "img": "https://picsum.photos/seed/sideboard/400/500"},
        {"name": "Brass Lamp", "price": "$215", "img": "https://picsum.photos/seed/lamp/400/500"},
        {"name": "Wool Rug", "price": "$340", "img": "https://picsum.photos/seed/rug/400/500"},
        {"name": "Stone Bowl", "price": "$67", "img": "https://picsum.photos/seed/bowl/400/500"},
    ]

    # --- Scroll state tracking for hero shadow ---
    hero_shadow_container = ft.Ref[ft.Container]()
    hero_opacity_ctrl = ft.Ref[ft.Container]()

    def on_scroll(e):
        scroll_y = e.pixels or 0.0
        intensity = min(abs(scroll_y) / 80.0, 1.0)
        if hero_shadow_container.current:
            hero_shadow_container.current.shadow = ft.BoxShadow(
                spread_radius=0,
                blur_radius=8 + (12 * intensity),
                color=ft.Colors.with_opacity(0.08 + (0.12 * intensity), ft.Colors.BLACK),
                offset=ft.Offset(0, 2 + (4 * intensity)),
                blur_style=ft.BlurStyle.NORMAL,
            )
            hero_shadow_container.current.update()

    # --- Hero ---
    hero = ft.Container(
        ref=hero_shadow_container,
        border_radius=ft.BorderRadius.only(bottom_left=24, bottom_right=24),
        clip_behavior=ft.ClipBehavior.ANTI_ALIAS,
        shadow=ft.BoxShadow(
            spread_radius=0,
            blur_radius=8,
            color=ft.Colors.with_opacity(0.08, ft.Colors.BLACK),
            offset=ft.Offset(0, 2),
            blur_style=ft.BlurStyle.NORMAL,
        ),
        gradient=ft.LinearGradient(
            begin=ft.Alignment.TOP_LEFT,
            end=ft.Alignment.BOTTOM_RIGHT,
            colors=[ft.Colors.SURFACE, ft.Colors.SURFACE_CONTAINER],
        ),
        padding=ft.Padding.only(left=24, right=24, top=56, bottom=28),
        content=ft.Column(
            spacing=4,
            controls=[
                ft.Row(
                    alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
                    controls=[
                        ft.Container(
                            width=40,
                            height=40,
                            border_radius=ft.BorderRadius.all(12),
                            bgcolor=ft.Colors.with_opacity(0.06, ft.Colors.ON_SURFACE),
                            alignment=ft.Alignment.CENTER,
                            content=ft.Icon(ft.Icons.MENU_ROUNDED, size=20, color=ft.Colors.ON_SURFACE),
                        ),
                        ft.Container(
                            width=40,
                            height=40,
                            border_radius=ft.BorderRadius.all(12),
                            bgcolor=ft.Colors.with_opacity(0.06, ft.Colors.ON_SURFACE),
                            alignment=ft.Alignment.CENTER,
                            content=ft.Icon(ft.Icons.NOTIFICATIONS_NONE_ROUNDED, size=20, color=ft.Colors.ON_SURFACE),
                        ),
                    ],
                ),
                ft.Container(height=12),
                ft.Text("Discover", size=32, weight=ft.FontWeight.W_700, color=ft.Colors.ON_SURFACE),
                ft.Text(
                    "Curated objects for considered living.",
                    size=15,
                    color=ft.Colors.with_opacity(0.55, ft.Colors.ON_SURFACE),
                ),
                ft.Container(height=8),
                ft.Container(
                    border_radius=ft.BorderRadius.all(14),
                    bgcolor=ft.Colors.SURFACE_CONTAINER_HIGHEST,
                    padding=ft.Padding.symmetric(horizontal=16, vertical=14),
                    content=ft.Row(
                        spacing=12,
                        controls=[
                            ft.Icon(ft.Icons.SEARCH_ROUNDED, size=20, color=ft.Colors.with_opacity(0.4, ft.Colors.ON_SURFACE)),
                            ft.Text("Search products...", size=14, color=ft.Colors.with_opacity(0.4, ft.Colors.ON_SURFACE)),
                        ],
                    ),
                ),
            ],
        ),
    )

    # --- Category chips ---
    categories = ["All", "Ceramics", "Textiles", "Furniture", "Lighting"]
    active_chip = 0

    def build_chips():
        chips = []
        for i, cat in enumerate(categories):
            is_active = i == active_chip
            chips.append(
                ft.Container(
                    on_click=lambda e, idx=i: select_chip(idx),
                    border_radius=ft.BorderRadius.all(10),
                    bgcolor=ft.Colors.PRIMARY if is_active else ft.Colors.with_opacity(0.05, ft.Colors.ON_SURFACE),
                    padding=ft.Padding.symmetric(horizontal=18, vertical=10),
                    animate_opacity=300,
                    content=ft.Text(
                        cat,
                        size=13,
                        weight=ft.FontWeight.W_600,
                        color=ft.Colors.ON_PRIMARY if is_active else ft.Colors.with_opacity(0.6, ft.Colors.ON_SURFACE),
                    ),
                )
            )
        return chips

    chip_row_ref = ft.Ref[ft.Row]()

    def select_chip(idx):
        nonlocal active_chip
        active_chip = idx
        if chip_row_ref.current:
            chip_row_ref.current.controls = build_chips()
            chip_row_ref.current.update()

    chip_row = ft.Container(
        padding=ft.Padding.only(left=24, right=24, top=4, bottom=16),
        content=ft.Row(
            ref=chip_row_ref,
            spacing=8,
            scroll=ft.ScrollMode.HIDDEN,
            controls=build_chips(),
        ),
    )

    # --- Product card ---
    def product_card(product):
        return ft.Container(
            width=160,
            on_click=lambda e: None,
            ink=True,
            border_radius=ft.BorderRadius.all(16),
            clip_behavior=ft.ClipBehavior.ANTI_ALIAS,
            shadow=ft.BoxShadow(
                spread_radius=0,
                blur_radius=6,
                color=ft.Colors.with_opacity(0.06, ft.Colors.BLACK),
                offset=ft.Offset(0, 2),
                blur_style=ft.BlurStyle.NORMAL,
            ),
            content=ft.Column(
                spacing=0,
                controls=[
                    ft.Container(
                        height=180,
                        border_radius=ft.BorderRadius.only(top_left=16, top_right=16),
                        clip_behavior=ft.ClipBehavior.ANTI_ALIAS,
                        image=ft.DecorationImage(
                            src=product["img"],
                            fit=ft.BoxFit.COVER,
                        ),
                    ),
                    ft.Container(
                        padding=ft.Padding.all(14),
                        bgcolor=ft.Colors.SURFACE,
                        content=ft.Column(
                            spacing=4,
                            controls=[
                                ft.Text(product["name"], size=14, weight=ft.FontWeight.W_600, color=ft.Colors.ON_SURFACE),
                                ft.Row(
                                    alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
                                    controls=[
                                        ft.Text(product["price"], size=15, weight=ft.FontWeight.W_700, color=ft.Colors.PRIMARY),
                                        ft.Container(
                                            width=30,
                                            height=30,
                                            border_radius=ft.BorderRadius.all(9),
                                            bgcolor=ft.Colors.with_opacity(0.06, ft.Colors.PRIMARY),
                                            alignment=ft.Alignment.CENTER,
                                            content=ft.Icon(ft.Icons.ADD_ROUNDED, size=16, color=ft.Colors.PRIMARY),
                                        ),
                                    ],
                                ),
                            ],
                        ),
                    ),
                ],
            ),
        )

    product_grid = ft.Container(
        padding=ft.Padding.only(left=24, right=24),
        content=ft.Row(
            wrap=True,
            spacing=12,
            run_spacing=12,
            controls=[product_card(p) for p in products[:4]],
        ),
    )

    # --- Featured banner ---
    featured = ft.Container(
        margin=ft.Margin.only(left=24, right=24, top=24, bottom=8),
        border_radius=ft.BorderRadius.all(20),
        clip_behavior=ft.ClipBehavior.ANTI_ALIAS,
        gradient=ft.LinearGradient(
            begin=ft.Alignment.CENTER_LEFT,
            end=ft.Alignment.CENTER_RIGHT,
            colors=[ft.Colors.with_opacity(0.92, ft.Colors.PRIMARY), ft.Colors.with_opacity(0.78, ft.Colors.PRIMARY)],
        ),
        padding=ft.Padding.all(24),
        content=ft.Row(
            alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
            vertical_alignment=ft.CrossAxisAlignment.CENTER,
            controls=[
                ft.Column(
                    spacing=6,
                    controls=[
                        ft.Text("Spring Collection", size=11, weight=ft.FontWeight.W_600, color=ft.Colors.with_opacity(0.7, ft.Colors.ON_PRIMARY), style=ft.TextStyle(letter_spacing=1.5)),
                        ft.Text("New arrivals", size=22, weight=ft.FontWeight.W_700, color=ft.Colors.ON_PRIMARY),
                        ft.Container(height=4),
                        ft.Container(
                            border_radius=ft.BorderRadius.all(10),
                            bgcolor=ft.Colors.ON_PRIMARY,
                            padding=ft.Padding.symmetric(horizontal=20, vertical=10),
                            animate_opacity=400,
                            content=ft.Text("Shop Now", size=13, weight=ft.FontWeight.W_600, color=ft.Colors.PRIMARY),
                        ),
                    ],
                ),
                ft.Container(
                    width=90,
                    height=90,
                    border_radius=ft.BorderRadius.all(16),
                    image=ft.DecorationImage(
                        src="https://picsum.photos/seed/ceramic1/200/200",
                        fit=ft.BoxFit.COVER,
                    ),
                ),
            ],
        ),
    )

    # --- Bottom nav ---
    nav_icons = [ft.Icons.HOME_ROUNDED, ft.Icons.SEARCH_ROUNDED, ft.Icons.SHOPPING_BAG_OUTLINED, ft.Icons.PERSON_OUTLINED]
    nav_labels = ["Home", "Search", "Cart", "Profile"]
    nav_active = 0

    def build_nav():
        items = []
        for i, (icon, label) in enumerate(zip(nav_icons, nav_labels)):
            is_active = i == nav_active
            items.append(
                ft.Container(
                    on_click=lambda e, idx=i: select_nav(idx),
                    expand=True,
                    alignment=ft.Alignment.CENTER,
                    padding=ft.Padding.only(top=10, bottom=8),
                    content=ft.Column(
                        spacing=4,
                        horizontal_alignment=ft.CrossAxisAlignment.CENTER,
                        controls=[
                            ft.Icon(icon, size=22, color=ft.Colors.PRIMARY if is_active else ft.Colors.with_opacity(0.35, ft.Colors.ON_SURFACE)),
                            ft.Text(label, size=10, weight=ft.FontWeight.W_600 if is_active else ft.FontWeight.W_500, color=ft.Colors.PRIMARY if is_active else ft.Colors.with_opacity(0.35, ft.Colors.ON_SURFACE)),
                        ],
                    ),
                )
            )
        return items

    nav_ref = ft.Ref[ft.Row]()

    def select_nav(idx):
        nonlocal nav_active
        nav_active = idx
        if nav_ref.current:
            nav_ref.current.controls = build_nav()
            nav_ref.current.update()

    bottom_nav = ft.Container(
        ref=nav_ref,
        bgcolor=ft.Colors.SURFACE,
        shadow=ft.BoxShadow(
            spread_radius=0,
            blur_radius=10,
            color=ft.Colors.with_opacity(0.06, ft.Colors.BLACK),
            offset=ft.Offset(0, -2),
            blur_style=ft.BlurStyle.NORMAL,
        ),
        padding=ft.Padding.only(bottom=8),
        content=ft.Row(controls=build_nav()),
    )

    # --- Scrollable body ---
    body = ft.Column(
        expand=True,
        scroll=ft.ScrollMode.AUTO,
        spacing=0,
        on_scroll=on_scroll,
        controls=[
            hero,
            chip_row,
            ft.Container(
                padding=ft.Padding.only(left=24, right=24, bottom=8),
                content=ft.Row(
                    alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
                    vertical_alignment=ft.CrossAxisAlignment.CENTER,
                    controls=[
                        ft.Text("Popular", size=18, weight=ft.FontWeight.W_700, color=ft.Colors.ON_SURFACE),
                        ft.Text("See all", size=13, color=ft.Colors.PRIMARY, weight=ft.FontWeight.W_500),
                    ],
                ),
            ),
            product_grid,
            featured,
            ft.Container(height=24),
        ],
    )

    # --- Assemble ---
    page.add(
        ft.Container(
            expand=True,
            bgcolor=ft.Colors.SURFACE,
            content=ft.Column(
                spacing=0,
                controls=[
                    ft.Container(expand=True, content=body),
                    bottom_nav,
                ],
            ),
        )
    )


ft.run(main)
