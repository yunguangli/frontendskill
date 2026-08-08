"""KFC-inspired mobile food-ordering UI built on Flet primitives.

Single brand system (red / white / black / yellow), real photography via
picsum placeholders, and one locked corner-radius scale. Everything is a
ft.Container; tactile states use ink + implicit animate_scale.

Run:  flet run src/main3.py  (or:  python src/main3.py)
"""

import time

import flet as ft

# --------------------------------------------------------------------------- #
# Brand tokens
# --------------------------------------------------------------------------- #
KFC_RED = "#E4002B"
KFC_RED_DEEP = "#B0001E"
KFC_RED_TINT = "#FFE4E9"
KFC_YELLOW = "#FFB700"
KFC_YELLOW_DEEP = "#F59E00"
KFC_BLACK = "#16130F"
KFC_GREY = "#6F6A62"
KFC_CREAM = "#FFF8F0"
KFC_WHITE = "#FFFFFF"

RADIUS_CARD = 20
RADIUS_CHIP = 14
RADIUS_PILL = 999


# --------------------------------------------------------------------------- #
# Shared decorations
# --------------------------------------------------------------------------- #
def hairline():
    return ft.Border.all(width=1, color=ft.Colors.with_opacity(0.08, ft.Colors.OUTLINE_VARIANT))


def red_glow(blur=26, dy=10, opacity=0.32):
    return ft.BoxShadow(
        blur_radius=blur,
        color=ft.Colors.with_opacity(opacity, KFC_RED),
        offset=ft.Offset(0, dy),
    )


def soft_shadow(blur=22, dy=8, opacity=0.10):
    return ft.BoxShadow(
        blur_radius=blur,
        color=ft.Colors.with_opacity(opacity, KFC_BLACK),
        offset=ft.Offset(0, dy),
    )


def red_gradient():
    return ft.LinearGradient(
        begin=ft.Alignment.TOP_LEFT,
        end=ft.Alignment.BOTTOM_RIGHT,
        colors=[KFC_RED_DEEP, KFC_RED],
    )


def press_pulse(page, ctrl):
    ctrl.scale = 0.955
    ctrl.update()

    def release():
        time.sleep(0.1)
        ctrl.scale = 1.0
        ctrl.update()

    page.run_thread(release)


# --------------------------------------------------------------------------- #
# Menu data
# --------------------------------------------------------------------------- #
MENU = {
    "Burgers": [
        {"name": "Zinger Burger", "desc": "Crispy fillet, zingy mayo", "price": 99, "kcal": "512",
         "img": "https://picsum.photos/seed/kfc-zinger/600/420"},
        {"name": "Classic Chicken Burger", "desc": "Golden fried, creamy slaw", "price": 89, "kcal": "480",
         "img": "https://picsum.photos/seed/kfc-classic/600/420"},
        {"name": "Tower Burger", "desc": "Two fillets, cheese & sauce", "price": 149, "kcal": "640",
         "img": "https://picsum.photos/seed/kfc-tower/600/420"},
    ],
    "Chicken": [
        {"name": "2PC Hot & Crispy", "desc": "Two golden seasoned pieces", "price": 129, "kcal": "580",
         "img": "https://picsum.photos/seed/kfc-2pc/600/420"},
        {"name": "Hot Wings (8 pc)", "desc": "Fiery glazed wings", "price": 249, "kcal": "760",
         "img": "https://picsum.photos/seed/kfc-wings/600/420"},
        {"name": "9PC Family Bucket", "desc": "Feed the whole crew", "price": 499, "kcal": "1980",
         "img": "https://picsum.photos/seed/kfc-bucket/600/420"},
    ],
    "Sides": [
        {"name": "Large Fries", "desc": "Sea-salted & extra crispy", "price": 79, "kcal": "410",
         "img": "https://picsum.photos/seed/kfc-fries/600/420"},
        {"name": "Mashed Bowl & Gravy", "desc": "Creamy, buttery mash", "price": 89, "kcal": "230",
         "img": "https://picsum.photos/seed/kfc-mash/600/420"},
        {"name": "Coleslaw (R)", "desc": "Fresh & crunchy cabbage", "price": 49, "kcal": "120",
         "img": "https://picsum.photos/seed/kfc-slaw/600/420"},
        {"name": "Pepsi, 500ml", "desc": "Ice-cold and fizzy", "price": 49, "kcal": "210",
         "img": "https://picsum.photos/seed/kfc-pepsi/600/420"},
    ],
}

DEAL_IMG = "https://picsum.photos/seed/kfc-hero/640/480"


# --------------------------------------------------------------------------- #
# App
# --------------------------------------------------------------------------- #
def main(page: ft.Page):
    page.title = "KFC · Colonel's Kitchen"
    page.theme_mode = ft.ThemeMode.LIGHT
    page.bgcolor = ft.Colors.BLACK
    page.padding = 0
    page.spacing = 0
    page.horizontal_alignment = ft.CrossAxisAlignment.CENTER

    # ---------------- cart state & refs ----------------------------------- #
    cart = {}  # name -> {"price": int, "qty": int}
    fab_label = ft.Ref[ft.Text]()
    bar_count = ft.Ref[ft.Text]()
    bar_total = ft.Ref[ft.Text]()
    snack = None  # strong ref (ft.Ref is weakref-based and would GC the dialog)
    cart_sheet = None
    _snack_added = [False]
    _sheet_added = [False]

    def show_snack(msg):
        if not _snack_added[0]:
            page.overlay.append(snack)
            _snack_added[0] = True
        snack.content = ft.Text(
            msg,
            size=13,
            weight=ft.FontWeight.W_600,
            color=KFC_WHITE,
        )
        snack.open = True
        page.update()

    def cart_totals():
        qty = sum(v["qty"] for v in cart.values())
        price = sum(v["qty"] * v["price"] for v in cart.values())
        return qty, price

    def refresh_cart_ui():
        qty, price = cart_totals()
        fab_label.current.value = f"{qty} item{'s' if qty != 1 else ''} · ₹{price}"
        bar_count.current.value = f"{qty} item{'s' if qty != 1 else ''}"
        bar_total.current.value = f"₹{price}"
        page.update()

    def add_to_cart(name, price):
        if name in cart:
            cart[name]["qty"] += 1
        else:
            cart[name] = {"price": price, "qty": 1}
        refresh_cart_ui()
        show_snack(f"Added {name}")

    # ---------------- header ---------------------------------------------- #
    header = ft.Container(
        bgcolor=KFC_WHITE,
        padding=ft.Padding.only(left=18, right=18, top=14, bottom=10),
        content=ft.Column(
            spacing=12,
            controls=[
                ft.Row(
                    alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
                    controls=[
                        ft.Row(
                            spacing=10,
                            controls=[
                                ft.Container(
                                    width=42,
                                    height=42,
                                    border_radius=ft.BorderRadius.all(13),
                                    gradient=red_gradient(),
                                    shadow=red_glow(blur=16, dy=6, opacity=0.28),
                                    alignment=ft.Alignment.CENTER,
                                    content=ft.Text(
                                        "KFC",
                                        size=15,
                                        weight=ft.FontWeight.W_900,
                                        italic=True,
                                        color=KFC_WHITE,
                                    ),
                                ),
                                ft.Column(
                                    spacing=0,
                                    controls=[
                                        ft.Text("Colonel's Kitchen", size=16,
                                                weight=ft.FontWeight.W_800, color=KFC_BLACK),
                                        ft.Text("Bengaluru · 12 min away", size=12,
                                                color=KFC_GREY),
                                    ],
                                ),
                            ],
                        ),
                        ft.Container(
                            width=40,
                            height=40,
                            border_radius=ft.BorderRadius.all(13),
                            bgcolor=KFC_RED_TINT,
                            ink=True,
                            on_click=lambda e: show_snack("You have 12 reward points"),
                            alignment=ft.Alignment.CENTER,
                            content=ft.Icon(ft.Icons.STAR, size=20, color=KFC_RED),
                        ),
                    ],
                ),
                ft.Row(
                    controls=[
                        ft.Container(
                            expand=True,
                            height=44,
                            border_radius=ft.BorderRadius.all(14),
                            bgcolor=KFC_CREAM,
                            border=hairline(),
                            padding=ft.Padding.symmetric(horizontal=12),
                            content=ft.Row(
                                spacing=8,
                                controls=[
                                    ft.Icon(ft.Icons.LOCATION_ON, size=18, color=KFC_RED),
                                    ft.Text("Home - 221B, Brigade Road", size=13,
                                            weight=ft.FontWeight.W_600, color=KFC_BLACK),
                                ],
                            ),
                        ),
                        ft.Container(
                            width=44,
                            height=44,
                            border_radius=ft.BorderRadius.all(14),
                            bgcolor=KFC_CREAM,
                            border=hairline(),
                            ink=True,
                            on_click=lambda e: show_snack("Search coming soon"),
                            alignment=ft.Alignment.CENTER,
                            content=ft.Icon(ft.Icons.SEARCH, size=20, color=KFC_BLACK),
                        ),
                    ],
                ),
            ],
        ),
    )

    # ---------------- hero deal banner ------------------------------------ #
    hero = ft.Container(
        height=178,
        margin=ft.Margin.only(left=16, right=16, top=6, bottom=8),
        border_radius=ft.BorderRadius.all(24),
        gradient=red_gradient(),
        shadow=red_glow(blur=30, dy=12, opacity=0.34),
        clip_behavior=ft.ClipBehavior.ANTI_ALIAS,
        on_click=lambda e: show_snack("Deal: 2PC Crispy Meal ₹199"),
        content=ft.Row(
            vertical_alignment=ft.CrossAxisAlignment.STRETCH,
            controls=[
                ft.Container(
                    expand=True,
                    padding=ft.Padding.all(20),
                    alignment=ft.Alignment.CENTER_LEFT,
                    content=ft.Column(
                        spacing=8,
                        horizontal_alignment=ft.CrossAxisAlignment.START,
                        controls=[
                            ft.Container(
                                padding=ft.Padding.symmetric(horizontal=10, vertical=5),
                                border_radius=ft.BorderRadius.all(RADIUS_PILL),
                                bgcolor=KFC_YELLOW,
                                shadow=ft.BoxShadow(
                                    blur_radius=14, color=ft.Colors.with_opacity(0.35, KFC_YELLOW_DEEP),
                                    offset=ft.Offset(0, 4),
                                ),
                                content=ft.Row(
                                    spacing=5,
                                    controls=[
                                        ft.Icon(ft.Icons.LOCAL_FIRE_DEPARTMENT, size=14, color=KFC_BLACK),
                                        ft.Text("HOT DEAL", size=11, weight=ft.FontWeight.W_800,
                                                color=KFC_BLACK),
                                    ],
                                ),
                            ),
                            ft.Text("2PC CRISPY MEAL", size=23, weight=ft.FontWeight.W_900,
                                    color=KFC_WHITE),
                            ft.Text("2 pieces + fries + iced cola", size=13,
                                    color=ft.Colors.with_opacity(0.85, KFC_WHITE)),
                            ft.Row(
                                vertical_alignment=ft.CrossAxisAlignment.CENTER,
                                spacing=8,
                                controls=[
                                    ft.Text("₹199", size=20, weight=ft.FontWeight.W_900,
                                            color=KFC_YELLOW),
                                    ft.Text("₹299", size=13, weight=ft.FontWeight.W_600,
                                            color=ft.Colors.with_opacity(0.6, KFC_WHITE),
                                            style=ft.TextStyle(decoration=ft.TextDecoration.LINE_THROUGH,
                                                               decoration_color=ft.Colors.with_opacity(0.6, KFC_WHITE))),
                                ],
                            ),
                        ],
                    ),
                ),
                ft.Container(
                    width=130,
                    alignment=ft.Alignment.CENTER,
                    image=ft.DecorationImage(src=DEAL_IMG, fit=ft.BoxFit.COVER),
                ),
            ],
        ),
    )

    # ---------------- menu item card -------------------------------------- #
    def build_item(item):
        name = item["name"]
        price = item["price"]
        add_btn = ft.Ref[ft.Container]()

        def on_add(e):
            press_pulse(page, add_btn.current)
            add_to_cart(name, price)

        return ft.Container(
            margin=ft.Margin.only(left=16, right=16, top=6, bottom=6),
            border_radius=ft.BorderRadius.all(RADIUS_CARD),
            bgcolor=KFC_WHITE,
            border=hairline(),
            shadow=soft_shadow(blur=18, dy=6, opacity=0.08),
            clip_behavior=ft.ClipBehavior.ANTI_ALIAS,
            on_click=lambda e: show_snack(f"{name} · {item['kcal']} kcal"),
            content=ft.Column(
                spacing=0,
                controls=[
                    ft.Container(
                        height=132,
                        image=ft.DecorationImage(src=item["img"], fit=ft.BoxFit.COVER),
                    ),
                    ft.Container(
                        padding=ft.Padding.all(14),
                        content=ft.Column(
                            spacing=8,
                            controls=[
                                ft.Row(
                                    alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
                                    controls=[
                                        ft.Text(name, size=16, weight=ft.FontWeight.W_800,
                                                color=KFC_BLACK),
                                        ft.Container(
                                            padding=ft.Padding.symmetric(horizontal=7, vertical=3),
                                            border_radius=ft.BorderRadius.all(RADIUS_PILL),
                                            bgcolor=KFC_CREAM,
                                            content=ft.Text(item["kcal"] + " kcal", size=10,
                                                            weight=ft.FontWeight.W_600,
                                                            color=KFC_GREY),
                                        ),
                                    ],
                                ),
                                ft.Text(item["desc"], size=13, color=KFC_GREY),
                                ft.Row(
                                    alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
                                    vertical_alignment=ft.CrossAxisAlignment.CENTER,
                                    controls=[
                                        ft.Column(
                                            spacing=0,
                                            controls=[
                                                ft.Text(f"₹{price}", size=18,
                                                        weight=ft.FontWeight.W_900, color=KFC_RED),
                                                ft.Text("incl. of taxes", size=10, color=KFC_GREY),
                                            ],
                                        ),
                                        ft.Container(
                                            ref=add_btn,
                                            ink=True,
                                            on_click=on_add,
                                            padding=ft.Padding.symmetric(horizontal=16, vertical=9),
                                            border_radius=ft.BorderRadius.all(RADIUS_PILL),
                                            gradient=red_gradient(),
                                            shadow=red_glow(blur=14, dy=5, opacity=0.28),
                                            animate_scale=150,
                                            content=ft.Row(
                                                spacing=4,
                                                controls=[
                                                    ft.Icon(ft.Icons.ADD, size=16, color=KFC_WHITE),
                                                    ft.Text("ADD", size=13, weight=ft.FontWeight.W_800,
                                                            color=KFC_WHITE),
                                                ],
                                            ),
                                        ),
                                    ],
                                ),
                            ],
                        ),
                    ),
                ],
            ),
        )

    # ---------------- category tabs --------------------------------------- #
    tab_bar = ft.TabBar(
        scrollable=False,
        tab_alignment=ft.TabAlignment.FILL,
        indicator_color=KFC_RED,
        indicator_thickness=3,
        label_color=KFC_RED,
        label_text_style=ft.TextStyle(size=14, weight=ft.FontWeight.W_800),
        unselected_label_color=KFC_GREY,
        unselected_label_text_style=ft.TextStyle(size=14, weight=ft.FontWeight.W_600),
        tabs=[ft.Tab(label=label) for label in MENU],
    )

    tab_views = []
    for label, items in MENU.items():
        tab_views.append(
            ft.Column(
                expand=True,
                scroll=ft.ScrollMode.ADAPTIVE,
                spacing=0,
                controls=[
                    ft.Container(
                        padding=ft.Padding.all(16),
                        content=ft.Row(
                            alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
                            vertical_alignment=ft.CrossAxisAlignment.CENTER,
                            controls=[
                                ft.Text(f"{label}", size=17, weight=ft.FontWeight.W_800,
                                        color=KFC_BLACK),
                                ft.Row(
                                    spacing=5,
                                    controls=[
                                        ft.Icon(ft.Icons.OUTDOOR_GRILL, size=15, color=KFC_RED),
                                        ft.Text(f"{len(items)} items", size=12,
                                                weight=ft.FontWeight.W_600, color=KFC_GREY),
                                    ],
                                ),
                            ],
                        ),
                    ),
                    *[build_item(i) for i in items],
                    ft.Container(height=8),
                ],
            )
        )

    tabs = ft.Tabs(
        selected_index=0,
        length=len(MENU),
        expand=True,
        animation_duration=250,
        content=ft.Column(
            expand=True,
            spacing=0,
            controls=[tab_bar, ft.TabBarView(expand=True, controls=tab_views)],
        ),
    )

    # ---------------- checkout bar ---------------------------------------- #
    checkout_bar = ft.Container(
        bgcolor=KFC_WHITE,
        padding=ft.Padding.only(left=18, right=18, top=10, bottom=12),
        border=ft.Border(
            top=ft.BorderSide(1, ft.Colors.with_opacity(0.08, ft.Colors.OUTLINE_VARIANT)),
        ),
        shadow=ft.BoxShadow(
            blur_radius=24, color=ft.Colors.with_opacity(0.16, KFC_BLACK),
            offset=ft.Offset(0, -6),
        ),
        content=ft.Row(
            alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
            vertical_alignment=ft.CrossAxisAlignment.CENTER,
            controls=[
                ft.Column(
                    expand=True,
                    spacing=1,
                    controls=[
                        ft.Text("0 items", ref=bar_count, size=12, color=KFC_GREY),
                        ft.Text("₹0", ref=bar_total, size=22,
                                weight=ft.FontWeight.W_900, color=KFC_RED),
                    ],
                ),
                ft.Row(
                    spacing=6,
                    controls=[
                        ft.Icon(ft.Icons.DONE_ALL, size=16, color=ft.Colors.with_opacity(0.45, KFC_GREY)),
                        ft.Text("Taxes included", size=12, color=ft.Colors.with_opacity(0.6, KFC_GREY)),
                    ],
                ),
            ],
        ),
    )

    # ---------------- floating cart button -------------------------------- #
    fab = ft.FloatingActionButton(
        content=ft.Row(
            spacing=9,
            controls=[
                ft.Icon(ft.Icons.SHOPPING_BAG, size=22, color=KFC_WHITE),
                ft.Text("0 items · ₹0", ref=fab_label, size=14,
                        weight=ft.FontWeight.W_800, color=KFC_WHITE),
            ],
        ),
        bgcolor=KFC_RED,
        shape=ft.RoundedRectangleBorder(radius=ft.BorderRadius.all(RADIUS_PILL)),
        elevation=6,
        on_click=lambda e: open_cart(),
    )
    page.floating_action_button = fab

    # ---------------- cart bottom sheet ------------------------------------ #
    def open_cart():
        if not _sheet_added[0]:
            page.overlay.append(cart_sheet)
            page.update()
            _sheet_added[0] = True
        rebuild_sheet()
        cart_sheet.open = True
        page.update()

    def close_cart():
        cart_sheet.open = False
        page.update()

    def rebuild_sheet():
        qty, price = cart_totals()
        if not cart:
            cart_sheet.content = ft.Container(
                padding=ft.Padding.only(top=28, bottom=30),
                content=ft.Column(
                    horizontal_alignment=ft.CrossAxisAlignment.CENTER,
                    spacing=10,
                    controls=[
                        ft.Container(
                            width=64, height=64,
                            border_radius=ft.BorderRadius.all(20),
                            bgcolor=KFC_RED_TINT,
                            alignment=ft.Alignment.CENTER,
                            content=ft.Icon(ft.Icons.SHOPPING_BAG,
                                            size=30, color=KFC_RED),
                        ),
                        ft.Text("Your bucket is empty", size=17, weight=ft.FontWeight.W_800,
                                color=KFC_BLACK),
                        ft.Text("Add something crispy from the menu", size=13, color=KFC_GREY),
                        ft.Container(
                            margin=ft.Margin.only(top=6),
                            on_click=lambda e: close_cart(),
                            ink=True,
                            padding=ft.Padding.symmetric(horizontal=22, vertical=11),
                            border_radius=ft.BorderRadius.all(RADIUS_PILL),
                            gradient=red_gradient(),
                            content=ft.Text("BROWSE MENU", size=13, weight=ft.FontWeight.W_800,
                                            color=KFC_WHITE),
                        ),
                    ],
                ),
            )
            return

        def step(name, delta):
            cart[name]["qty"] += delta
            if cart[name]["qty"] <= 0:
                del cart[name]
            refresh_cart_ui()
            rebuild_sheet()
            cart_sheet.open = True
            page.update()

        stepper_rows = []
        for name, v in cart.items():
            stepper_rows.append(
                ft.Container(
                    padding=ft.Padding.symmetric(vertical=6, horizontal=4),
                    content=ft.Row(
                        controls=[
                            ft.Row(
                                expand=True,
                                spacing=10,
                                controls=[
                                    ft.Container(
                                        width=44, height=44,
                                        border_radius=ft.BorderRadius.all(12),
                                        image=ft.DecorationImage(src=item_img(name), fit=ft.BoxFit.COVER),
                                    ),
                                    ft.Column(
                                        expand=True,
                                        spacing=1,
                                        controls=[
                                            ft.Text(name, size=14, weight=ft.FontWeight.W_700,
                                                    color=KFC_BLACK),
                                            ft.Text(f"₹{v['price']} ea", size=12, color=KFC_GREY),
                                        ],
                                    ),
                                ],
                            ),
                            ft.Container(
                                border_radius=ft.BorderRadius.all(RADIUS_PILL),
                                border=hairline(),
                                bgcolor=KFC_WHITE,
                                padding=ft.Padding.symmetric(horizontal=6, vertical=4),
                                content=ft.Row(
                                    spacing=2,
                                    controls=[
                                        ft.IconButton(
                                            icon=ft.Icons.REMOVE, icon_size=16, icon_color=KFC_BLACK,
                                            bgcolor=KFC_CREAM,
                                            on_click=lambda e, n=name: step(n, -1),
                                        ),
                                        ft.Text(str(v["qty"]), size=14, weight=ft.FontWeight.W_800,
                                                color=KFC_BLACK, width=22, text_align=ft.TextAlign.CENTER),
                                        ft.IconButton(
                                            icon=ft.Icons.ADD, icon_size=16, icon_color=KFC_WHITE,
                                            bgcolor=KFC_RED,
                                            on_click=lambda e, n=name: step(n, 1),
                                        ),
                                    ],
                                ),
                            ),
                        ],
                    ),
                )
            )
            stepper_rows.append(
                ft.Container(
                    padding=ft.Padding.symmetric(horizontal=4),
                    border=ft.Border(
                        bottom=ft.BorderSide(1, ft.Colors.with_opacity(0.06, ft.Colors.OUTLINE_VARIANT)),
                    ),
                    content=ft.Row(
                        alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
                        controls=[
                            ft.Text("Subtotal", size=12, color=KFC_GREY),
                            ft.Text(f"₹{v['price'] * v['qty']}", size=13,
                                    weight=ft.FontWeight.W_700, color=KFC_BLACK),
                        ],
                    ),
                    height=30,
                )
            )

        cart_sheet.content = ft.Container(
            padding=ft.Padding.all(20),
            content=ft.Column(
                spacing=4,
                controls=[
                    ft.Text("YOUR BUCKET", size=11, weight=ft.FontWeight.W_800, color=KFC_RED,
                            style=ft.TextStyle(letter_spacing=1.5)),
                ft.Text(f"{qty} item{'s' if qty != 1 else ''} · {price} kcal order", size=12, color=KFC_GREY),
                *stepper_rows,
                ft.Container(
                    margin=ft.Margin.only(top=10, bottom=10),
                    padding=ft.Padding.all(14),
                    border_radius=ft.BorderRadius.all(RADIUS_CARD),
                    gradient=red_gradient(),
                    shadow=red_glow(blur=20, dy=8, opacity=0.32),
                    content=ft.Row(
                        alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
                        controls=[
                            ft.Text("To Pay", size=13, weight=ft.FontWeight.W_700,
                                    color=ft.Colors.with_opacity(0.85, KFC_WHITE)),
                            ft.Text(f"₹{price}", size=20, weight=ft.FontWeight.W_900, color=KFC_WHITE),
                        ],
                    ),
                ),
                ft.Container(
                    on_click=lambda e: checkout(),
                    ink=True,
                    padding=ft.Padding.symmetric(horizontal=20, vertical=14),
                    border_radius=ft.BorderRadius.all(RADIUS_PILL),
                    bgcolor=KFC_BLACK,
                    alignment=ft.Alignment.CENTER,
                    content=ft.Column(
                        horizontal_alignment=ft.CrossAxisAlignment.CENTER,
                        spacing=2,
                        controls=[
                            ft.Text("PLACE ORDER", size=14, weight=ft.FontWeight.W_800, color=KFC_WHITE),
                            ft.Text(f"COD · delivered in ~25 min", size=11,
                                    color=ft.Colors.with_opacity(0.6, KFC_WHITE)),
                        ],
                    ),
                ),
            ],
            ),
        )
        page.update()

    def item_img(name):
        for items in MENU.values():
            for i in items:
                if i["name"] == name:
                    return i["img"]
        return DEAL_IMG

    def checkout():
        qty, price = cart_totals()
        cart_sheet.open = False
        page.update()
        show_snack(f"Order placed! {qty} item{'s' if qty != 1 else ''} for ₹{price}")

    def build_sheet():
        return ft.BottomSheet(
            bgcolor=KFC_CREAM,
            show_drag_handle=True,
            elevation=20,
            shape=ft.BorderRadius.only(top_left=26, top_right=26),
            content=ft.Container(padding=ft.Padding.all(20), content=ft.Column()),
        )

    cart_sheet = build_sheet()

    snack = ft.SnackBar(
        bgcolor=KFC_BLACK,
        behavior=ft.SnackBarBehavior.FLOATING,
        duration=1700,
        content=ft.Text("", size=13),
    )

    # ---------------- assemble phone frame -------------------------------- #
    main_column = ft.Column(
        expand=True,
        spacing=0,
        controls=[
            header,
            hero,
            tabs,
            checkout_bar,
        ],
    )

    frame = ft.Container(
        width=412,
        expand=True,
        bgcolor=KFC_CREAM,
        border=ft.Border.all(width=1, color=ft.Colors.with_opacity(0.06, ft.Colors.OUTLINE_VARIANT)),
        shadow=ft.BoxShadow(
            blur_radius=80, color=ft.Colors.with_opacity(0.35, KFC_BLACK),
            offset=ft.Offset(0, 24), spread_radius=8,
        ),
        content=main_column,
    )

    page.add(
        ft.Container(expand=True, bgcolor=ft.Colors.BLACK, alignment=ft.Alignment.CENTER, content=frame)
    )


if __name__ == "__main__":
    ft.run(main)
