---
name: flet-development
description: Use this skill for Flet development — desktop, web, and mobile (Android/iOS) apps, including camera (flet-camera) setup; Flet 0.85.0+ version compatibility issues; migrating from Flet 0.x to 0.85.0+; API errors with Tabs/Badge/Radio/BorderRadius/Dropdown controls; dialogs and snackbars on 0.86.x; async operations, layouts, and on-device debugging.
version: 1.1.0
disable: false
---

# Flet 1.0+ Development Guide

Expert guidance for developing Flet applications with version 1.0+ (>= 0.85.0), which introduces breaking changes from Flet 0.x and requires updated APIs, patterns, and best practices.

---

## ⚠️ CRITICAL: Before You Start

**When creating a new project, the very first thing must be:**

### ✅ Project creation decision tree

```
Need to create a new Flet project?
    ↓
【Do you already have a project directory and files?】
    ├─ No  → Use the official scaffolding: run `flet create`
    └─ Yes → Write code directly in the user's existing, prepared directory.
             By default, prefer editing an existing main.py.
    ↓
【If using `flet create`, check the generated files】
    ├─ pyproject.toml ✅
    ├─ src/main.py ✅
    └─ src/assets/ ✅
    ↓
【Start writing code in src/main.py】
```

### 🚨 Common mistakes

| Wrong behavior | Consequence | Correct approach |
|---------|------|---------|
| Writing code directly without running `flet create` | Missing standard structure and dependency management | **First step**: run `flet create` |
| Manually creating pyproject.toml | Version incompatibility, config errors | Use the official scaffolding |
| Creating main.py directly in the project root | Does not match the standard project structure | Write it in `src/main.py` |

### ⚡ Quick start

```bash
# Create a new project (recommended)
flet create

# Run the project
flet run
```

**⚠️ Important**: `flet create` will replace an existing `README.md` or `pyproject.toml` (if present). If the user wants to specify a project name, names containing uppercase letters or Chinese characters are not allowed, as they can affect later project packaging.

---

## When to Use

### ✅ Invoke this skill when:

| Trigger scenario | First action | Notes |
|---------|---------|------|
| **🎨 Creating a new Flet project** | ⚠️ **Immediately run `flet create`** | Generates the standard project structure (pyproject.toml, src/main.py, etc.) |
| **🔧 Developing any Flet feature** | ⚠️ **Review the example code and API reference** | ⚠️ Consult continuously — not just once! |
| **🖥️ Developing desktop / web apps** | Load this skill | Get the latest API guidance and best practices |
| **📱 Setting up the camera (mobile/web)** | Read [flet-camera (Mobile/Web Camera)](references/flet-camera.md) | cf. example `examples/21_flet_camera_mobile.py` |
| **🔄 Migrating from Flet 0.x** | Review Breaking Changes | Handle 79+ API changes |
| **🐛 Encountering API errors** | Check Critical API Traps | BorderRadius, Tabs, Colors, KeyboardEvent, Dropdown traps |
| **⚙️ Async operations** | Refer to Procedural Rules | File picker, dialogs, delays |
| **🎨 Theme and styling** | Check API Quick Reference | Colors, Alignment, Buttons, etc. |

### ❌ Do NOT invoke for:

- General Python questions unrelated to Flet
- Flet 0.x compatibility questions (use the migration guidance instead)

---

## Purpose

Flet 1.0+ introduces 79+ breaking changes from Flet 0.x, with all deprecated APIs removed. This skill provides:

1. **Accurate API usage** - Verified through Python inspect, not documentation alone
2. **Critical trap avoidance** - Common mistakes with BorderRadius, Tabs, Colors, Alignment
3. **Migration guidance** - Step-by-step migration from Flet 0.x
4. **Performance patterns** - Auto-update mechanism, batch operations
5. **Camera setup** - flet-camera on Android APK and web (see [references/flet-camera.md](references/flet-camera.md))

---

## Project Initialization

### Standard Project (Recommended)

To create a new Flet application from scratch:

```bash
flet create
```

This generates the standard project structure:
- `pyproject.toml` - Dependency management
- `src/main.py` - Application entry point
- `src/assets/` - Static resources
- `storage/` - Data and temp directories

**Note:** Replaces an existing `README.md` or `pyproject.toml` if present.

### Single-File Project

For quick prototypes or examples, create a single `.py` file:

```python
import flet as ft

def main(page: ft.Page):
    page.add(ft.Text("Hello, Flet!"))

ft.run(main)
```

---

## Auto-Update Mechanism

Flet 1.0+ automatically calls `page.update()` at the end of event handlers and the `main()` function in most cases.

### Default Behavior

```python
import flet as ft

def main(page: ft.Page):
    def button_click(e):
        page.controls.append(ft.Text("Clicked!"))
        # ✅ No need to call page.update() - auto-update enabled

    page.add(ft.Button(content=ft.Text("Click me"), on_click=button_click))

ft.run(main)
```

### Batch Operations (Optimization)

To optimize performance when adding many controls:

```python
def add_many_items(e):
    ft.context.disable_auto_update()  # Disable auto-update
    for i in range(100):
        page.controls.append(ft.Text(f"Item {i}"))
    page.update()  # Single update instead of 100

page.add(ft.Button(content=ft.Text("Add items"), on_click=add_many_items))
```

### Global Control

```python
import flet as ft

ft.context.disable_auto_update()  # Global disable

def main(page: ft.Page):
    page.add(ft.Text("Hello"))
    page.update()  # ⚠️ Must call explicitly

ft.run(main)
```

**Best Practice:** Keep auto-update enabled; disable it only for performance-sensitive batch operations.

---

## Core Workflow

### ⚠️ CRITICAL: Continuously consult the Skill (mandatory)

**Important lesson (2026-03-20):**
> I only consulted the skill at the beginning, then forgot to check it while writing code, which led to using a wrong API (`KeyboardEvent.event_type` does not exist).
> **You MUST keep consulting this skill's instructions and example code!**

**Mandatory workflow:**

```
Mandatory flow when developing a Flet feature:
    ↓
【Step 1: Check the Skill】
    ├─ View the API Quick Reference
    ├─ View the relevant example code
    └─ Check the breaking changes list
    ↓
【Step 2: Reference example code】
    ├─ 20+ complete examples in examples/
    └─ Must directly copy the structure of the example code
    ↓
【Step 3: Implement the feature】
    ├─ Modify based on the example code
    └─ Verify any uncertain API
    ↓
【Step 4: When a problem occurs】
    ├─ Immediately check error-quick-reference.md
    └─ See how the relevant examples use the API
```

**Prohibited behaviors:**
- ❌ Consulting the skill only once at the start, then writing code from memory
- ❌ Not referencing this skill's example code
- ❌ Guessing API usage from experience
- ❌ Not checking the breaking changes list

**Correct behaviors:**
- ✅ Consult the skill before developing each feature
- ✅ Find example code before using any API
- ✅ Use `inspect` to verify when uncertain
- ✅ When errors occur, immediately consult this skill's error guide

### ⚠️ Before Development (mandatory checklist)

```
1. 【Project structure check】
   ├─ Is there a pyproject.toml?
   ├─ Is there src/main.py?
   └─ No? → Run `flet create` ⚠️

2. 【API reference check】
   └─ Check [API Quick Reference](references/api-quick-reference.md)

3. 【Example code check】 ⚠️ mandatory step
   └─ Check the relevant examples in examples/

4. 【Uncertain API?】
   └─ Verify with inspect (see verification method below)
```

### Before Development

1. **Check API Quick Reference**: [references/api-quick-reference.md](references/api-quick-reference.md) - High-frequency API usage
2. **Review example code**: [examples/](examples/) - 20+ complete examples ⚠️ **mandatory step**
3. **Verify uncertain APIs with `inspect`** (see verification method below)

### When Errors Occur

1. **Quick diagnosis**: Check [references/error-quick-reference.md](references/error-quick-reference.md)
2. **Detailed troubleshooting**: Consult [references/error-guide.md](references/error-guide.md)

### API Verification (Mandatory)

**When uncertain about an API, verify with `inspect` - do not rely on documentation alone!**

```python
# Verify control constructor
python -c "import inspect; import flet as ft; print(inspect.signature(ft.BorderRadius.__init__))"

# Check if control exists
python -c "import flet as ft; print('exists' if hasattr(ft, 'CircleAvatar') else 'not exists')"

# List all methods
python -c "import flet as ft; print([m for m in dir(ft.Page) if not m.startswith('_')])"
```

---

## Critical API Traps

**Most error-prone APIs (always verify):**

| API | Common Mistake | Correct Usage |
|-----|---------------|---------------|
| **Threading UI** | Use `asyncio.run()` + `await page.run_task()` | Use plain `def` + `time.sleep()` + `page.run_task()` (fire-and-forget) |
| **Border.all()** | Use `ft.border.all()` | Use `ft.Border.all()` (uppercase B, >=0.80.0) |
| **Padding.symmetric()** | Use `ft.padding.symmetric()` | Use `ft.Padding.symmetric()` (uppercase P, >=0.80.0) |
| **KeyboardEvent** | Use `page.on_key_down` / `page.on_key_up` | Use `page.on_keyboard_event` only (no separate down/up events) |
| **KeyboardEvent** | Use `e.event_type` or `e.type` to distinguish keydown/keyup | ❌ No `event_type` or `type` attribute! Events repeat while key is pressed |
| **BorderRadius** | Use `ft.border_radius.all()` | Use `ft.BorderRadius.all()` (uppercase B, >=0.80.0) |
| **Colors** | Use `DARK_RED`, `DARK_BLUE` etc. | Use Material Design: `RED_900`, `BLUE_900` |
| **Tabs** | Use `tabs=[]` parameter | Use three-part pattern: `Tabs(content=..., length=N) + TabBar + TabBarView` |
| **TabBarView** | Omit `height` parameter | Must set `height` parameter to avoid `height is unbounded` error |
| **Icon** | Use `name=` parameter | Use `icon=` parameter |
| **Badge** | Use `label_style` or `small` | Only use `label=` parameter |
| **Radio** | Use standalone | Must wrap in `RadioGroup` |
| **App Launch** | Use `ft.app(target=main)` | Use `ft.run(main)` |
| **Colors** | Use `ft.colors` (lowercase s) | Use `ft.Colors` (uppercase C) |
| **Alignment** | Use `ft.alignment.center` | Use `ft.Alignment.CENTER` (uppercase A) |
| **Buttons** | Use `ft.ElevatedButton` or `text=` parameter | Use `ft.Button(content=...)` or `ft.FilledButton(content=...)` |
| **Image** | Use `src_base64=` parameter | Use `src=` only (base64 removed) |
| **Image pool / flicker** | Toggle `visible=False` to hide pooled `ft.Image`s | Zero-size (`width=0, height=0`); keep `visible=True` — Flet drops invisible children from the Dart tree and remounts (blank flash while decoding) |
| **Image pool / flicker** | Change `src` every frame on the same slot | Bind `src` once per logical entity; only reassign when the binding changes; prefer `gapless_playback=True` |
| **RawImage + overlays** | Depth-sort many `ft.Image`s on a `Stack` over `ft.RawImage` (reorder children each frame) | Bake z-tested content into the RawImage RGBA buffer when possible; Stack reorder/remount causes flicker and wrong overpaint |
| **View** | Omit `route` or `controls` | Must explicitly set `route=` and `controls=[]` |
| **Text** | Use `ft.Text(text=)` | Use `ft.Text(value=...)` |
| **session** | Use `page.session.get()` | Use `page.session.store.get()` |
| **session** | Use `page.session.set()` | Use `page.session.store.set()` |
| **session** | Use `page.session.clear()` | Use `page.session.store.clear()` |
| **Icons** | Use `ft.Icons.WINDOWS` | Use `ft.Icons.WINDOW` |
| **DragTargetEvent** | Use `x`, `y`, `offset` | Use `local_position` and `global_position` (since 0.85.0) |
| **Dialogs (0.86.x)** | Use `page.show_dialog()` / `page.open()` | Use `page.overlay.append(dlg)` + `dlg.open = True` (see below) |
| **flet-camera** | Call camera methods right after `stack.update()` | `await asyncio.sleep(0.3)` first — see [references/flet-camera.md](references/flet-camera.md) |

**Complete trap list**: See [references/api-quick-reference.md](references/api-quick-reference.md)

### Dropdown

```python
# ✅ Flet 1.0+ Dropdown
ft.Dropdown(
    label="Select option",
    value="a",
    options=[
        ft.DropdownOption("a", "Option A"),
        ft.DropdownOption("b", "Option B"),
    ],
    on_select=lambda e: print(f"Selected: {e.control.value}"),  # NOT on_change
)

# ❌ Common mistake
ft.Dropdown(
    on_change=lambda e: ...,  # ❌ TypeError: no on_change parameter
)
```

---

## Procedural Rules

### Application Launch

```python
# ✅ Flet 1.0+
ft.run(main)

# ❌ Flet 0.x (deprecated)
ft.app(target=main)
```

### Alignment

```python
# ✅ Flet 1.0+
ft.Alignment.CENTER
ft.Alignment.TOP_LEFT

# ❌ Flet 0.x (deprecated)
ft.alignment.center
```

### Event Handlers

```python
# ✅ Async API calls require async def
async def on_click(e):
    await file_picker.pick_files()

# ✅ Delays require asyncio.sleep
async def on_click(e):
    await asyncio.sleep(0.5)
```

### Service Controls

```python
# ✅ Register service controls explicitly
file_picker = ft.FilePicker()
page.services.append(file_picker)
```

### Dialogs (version note)

**On flet 0.86.x**, `page.open()`, `page.show_dialog()`, and `page.pop_dialog()` do **NOT exist** (they raise `AttributeError`; `show_dialog`/`pop_dialog` belong to newer flet / the live docs). `SnackBar` and `AlertDialog` are `DialogControl`s with an `open` property. Use `page.overlay` + `open`:

```python
# ✅ Display a dialog / snackbar (flet 0.86.x)
dlg = ft.AlertDialog(modal=True, title=ft.Text("Title"), content=ft.Text("Body"))
page.overlay.append(dlg)
dlg.open = True
page.update()

# ✅ Close it
dlg.open = False
page.update()

# ❌ page.open() does not exist in 0.86.x
# ❌ page.show_dialog() / page.pop_dialog() do not exist in 0.86.x
```

> ⚠️ An exception raised while displaying an error inside an `asyncio.create_task()` background task is swallowed silently — this is why Android bugs often appear as "click does nothing, no error". Always show errors through the working `page.overlay` + `open` API.

### SnackBar / BottomSheet

```python
# ✅ Correct usage
page.overlay.append(snackbar)
snackbar.open = True
page.update()

# ❌ page.snack_bar / page.bottom_sheet deprecated
```

### flet-camera (Mobile / Web Camera)

See the full verified guide: [references/flet-camera.md](references/flet-camera.md) and the runnable example `examples/21_flet_camera_mobile.py`.

Three traps that manifest as "click does nothing, no error" on Android:

1. **Mount race**: after `stack.controls.insert(0, camera)` + `stack.update()`, always `await asyncio.sleep(0.3)` before calling any camera method, otherwise the invoke hangs forever (no listener registered yet).
2. **Dialog API**: use `page.overlay.append(...)` + `open=True` for errors — `page.open` / `page.show_dialog` don't exist in 0.86.x.
3. **Teardown**: removing the Camera control stops the camera; do **not** call `pause_preview()` right before removing it (invoke response after removal crashes the session receive loop).

Also wire `camera.on_state_change` to surface `CameraStateEvent.error_description` (Android permission/init errors come through this event, not exceptions).

### FilePicker (Async Pattern)

```python
# ✅ Flet 1.0+ FilePicker with async/await
async def handle_pick_files(e):
    files = await ft.FilePicker().pick_files(allow_multiple=True)
    if files:
        selected_files.value = ", ".join(map(lambda f: f.name, files))

async def handle_save_file(e):
    save_file_path.value = await ft.FilePicker().save_file()

async def handle_get_directory_path(e):
    directory_path.value = await ft.FilePicker().get_directory_path()
```

### AlertDialog

```python
# ✅ Flet 1.0+ AlertDialog
dialog = ft.AlertDialog(
    title=ft.Text("Hello"),
    content=ft.Text("You are notified!"),
    alignment=ft.Alignment.CENTER,
    on_dismiss=lambda e: print("Dialog dismissed!"),
    title_padding=ft.Padding.all(25),
)

modal_dialog = ft.AlertDialog(
    modal=True,
    title=ft.Text("Please confirm"),
    content=ft.Text("Do you really want to delete all those files?"),
    actions=[
        ft.TextButton(content="Yes", on_click=lambda e: dlg_close(modal_dialog)),
        ft.TextButton(content="No", on_click=lambda e: dlg_close(modal_dialog)),
    ],
    actions_alignment=ft.MainAxisAlignment.END,
)
```

> **Note (0.86.x)**: display `AlertDialog` via `page.overlay.append(dialog); dialog.open = True; page.update()`; close via `dialog.open = False; page.update()` (see the Dialogs section above).

### Tabs (Three-Part Pattern)

```python
# ✅ Flet 1.0+ Tabs pattern
ft.Tabs(
    selected_index=1,
    length=3,
    expand=True,
    content=ft.Column(
        expand=True,
        controls=[
            ft.TabBar(
                tabs=[
                    ft.Tab(label="Tab 1", icon=ft.Icons.SETTINGS_PHONE),
                    ft.Tab(label="Tab 2", icon=ft.Icons.SETTINGS),
                    ft.Tab(label="Tab 3"),
                ]
            ),
            ft.TabBarView(
                expand=True,
                controls=[
                    ft.Container(content=ft.Text("This is Tab 1"), alignment=ft.Alignment.CENTER),
                    ft.Container(content=ft.Text("This is Tab 2"), alignment=ft.Alignment.CENTER),
                    ft.Container(content=ft.Text("This is Tab 3"), alignment=ft.Alignment.CENTER),
                ],
            ),
        ],
    ),
)
```

### Markdown with LaTeX

```python
# ✅ Flet 1.0+ Markdown with LaTeX support
markdown = """
# Flet Markdown & LaTeX Demo

Inline formula:
$E = mc^2$

Block formula:
$$
P + \\frac{1}{2} \\rho v^2 + \\rho g h = \\text{constant}
$$
"""

ft.Markdown(
    value=markdown,
    selectable=True,
    extension_set=ft.MarkdownExtensionSet.GITHUB_WEB,
    code_theme=ft.MarkdownCodeTheme.ATOM_ONE_DARK,
    latex_style=ft.TextStyle(color="purple"),
    latex_scale_factor=1.2,
)
```

### DragTargetEvent

```python
# ✅ Flet 1.0+ DragTargetEvent (since 0.85.0)
def on_drag_accept(e: ft.DragTargetEvent):
    # Use local_position for target-relative coordinates
    local_x = e.local_position.x
    local_y = e.local_position.y

    # Use global_position for global coordinates
    global_x = e.global_position.x
    global_y = e.global_position.y

    # ❌ Deprecated: e.x, e.y, e.offset (removed in 0.88.0)
```

---

## Development Checklist

### 🚨 Before Creating/Writing Code

- [ ] **【Most important】Have you run `flet create`?** (new projects must run this first)
- [ ] Check that pyproject.toml and src/main.py exist
- [ ] Use `ft.run(main)` to launch
- [ ] Use `ft.Colors.XXX` (uppercase C)
- [ ] Use `ft.Alignment.CENTER` (uppercase A)
- [ ] Use `icon=` parameter for Icon (not `name=`)
- [ ] BorderRadius parameters: `top_left/top_right/bottom_left/bottom_right` (not `tl/tr/bl/br`)
- [ ] Set `height` for TabBarView
- [ ] Verify uncertain APIs with `inspect`

### When Errors Occur

- [ ] Check if a deprecated API is called
- [ ] Verify the actual API signature with `inspect`
- [ ] Ensure async methods use `await` and `async def`
- [ ] Confirm service controls are added to `page.services`

---

## Resources

### Reference Documentation (Load as needed)

- **[API Quick Reference](references/api-quick-reference.md)** - High-frequency API usage (recommended first)
- **[Breaking Changes Guide](references/breaking-changes.md)** - Complete list of 79 changes
- **[Error Troubleshooting Guide](references/error-guide.md)** - Detailed error solutions
- **[flet-camera (Mobile/Web Camera)](references/flet-camera.md)** - Camera setup for Android/web plus the 3 silent-failure traps
- **[Discovery Log](references/discovery-log.md)** - Continuously updated findings

### Example Code (Reference as needed)

- `examples/01_basic_app.py` - Basic structure
- `examples/03_form_validation.py` - Form validation
- `examples/07_dialog_example.py` - Dialogs
- `examples/09_theme_styling.py` - Tabs three-part pattern
- `examples/10_navigation_menu.py` - Navigation menu
- `examples/21_flet_camera_mobile.py` - Camera (mobile/web), mount race + overlay error display
- Complete index: [examples/README.md](examples/README.md)

### New Discoveries

**Latest findings (2026-05-20):**
- `ft.Text(text=)` changed to `ft.Text(value=)`
- `ft.Image(src_base64=)` removed - use `src=` only
- `ft.View()` requires explicit `route=` and `controls=[]` properties
- FilePicker now uses async/await pattern with `await ft.FilePicker().pick_files()`
- AlertDialog has `on_dismiss` and `title_padding` parameters
- Tabs uses three-part pattern with `TabBar` and `TabBarView`
- Markdown supports LaTeX with `latex_style` and `latex_scale_factor` parameters
- `ft.Icons.ROBOT` does not exist, use `ft.Icons.ANDROID` instead
- `ft.CircleAvatar` exists and is usable
- Dialog API: `page.overlay.append(dlg)` + `dlg.open = True` on 0.86.x (`page.open` / `page.show_dialog` / `page.pop_dialog` do not exist there)
- **DragTargetEvent**: `local_position` and `global_position` added, `x`, `y`, and `offset` deprecated (since 0.85.0)

Track ongoing discoveries in [references/discovery-log.md](references/discovery-log.md).

---

**Applicable Version**: Flet >= 0.82.0 (verified against 0.86.4)
**Includes**: flet-camera (mobile/web) setup guide
**Last Updated**: 2026-08-04
