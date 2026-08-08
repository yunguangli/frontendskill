# flet-camera (Mobile / Web) Setup Guide

> Written from real debugging of **flet-camera == 0.86.4** on an **Android APK** and **Web**.
> Documents 3 critical traps that manifest as "click does nothing, no error" and their fixes — all verified on device.
> **Applies to**: flet / flet-camera >= 0.85.0 (the Dart camera plugin code is byte-identical between 0.86.0.dev2 and 0.86.4, so this guide covers both).

---

## 1. Dependency & Android permissions

`flet-camera` must match the `flet` major release:

```bash
uv add flet-camera
```

Declare permissions in `pyproject.toml`:

```toml
[tool.flet.android.permission]
"android.permission.CAMERA" = true
"android.permission.RECORD_AUDIO" = true
```

Notes:
- The CLI flags `--android-permissions android.permission.CAMERA=true` **merge** into the config (see `flet_cli/commands/build_base.py`); they do not overwrite other permissions declared in pyproject, and duplicating them does not drop permissions.
- Keep `RECORD_AUDIO` even when running with `enable_audio=False`.
- iOS needs `NSCameraUsageDescription` in Info.plist.
- The runtime permission dialog is triggered automatically by the flet-camera plugin (no need for flet-permission-handler).

---

## 2. Minimal working pattern

```python
import asyncio
import flet as ft
import flet_camera as fc

async def start_camera(page, stack, camera: fc.Camera) -> bool:
    # ⚠️ The Camera widget MUST be mounted before calling any camera method (Trap 1)
    stack.controls.insert(0, camera)   # insert at index 0 so preview sits under the UI
    stack.update()
    await asyncio.sleep(0.3)

    try:
        cameras = await camera.get_available_cameras()
        if not cameras:
            raise RuntimeError("No cameras found")
        await camera.initialize(
            description=cameras[0],
            resolution_preset=fc.ResolutionPreset.MEDIUM,
            enable_audio=False,
            image_format_group=fc.ImageFormatGroup.JPEG,
        )
    except Exception as ex:
        show_error(page, f"Camera failed: {ex}")
        return False
    return True
```

Frame capture has two platform-dependent paths:
- **Android / iOS**: `await camera.supports_image_streaming()` returns True → `await camera.start_image_stream()`, frames arrive via `camera.on_stream_image` (`CameraImageEvent.bytes`).
- **Web / desktop browser**: streaming is not supported → run an asyncio task that polls `await camera.take_picture()` in a loop.

---

## 3. Trap 1: Mount race — calling methods before the widget mounts hangs forever ⚠️

**Root cause**: The Dart Camera handler registers its invoke listener only in `initState` (after the widget mounts). The client's `Control.invokeMethod` (`packages/flet/lib/src/models/control.dart`) **waits indefinitely** for a listener; the Python `session.invoke_method` defaults to `timeout=None`, also waiting forever.

**Symptom (the most common Android "click does nothing")**: tapping Start Camera shows no permission dialog, no error, no UI change — `get_available_cameras()` never resolves.

**Fix**: after inserting into the Stack and calling `stack.update()`, always `await asyncio.sleep(0.3)` before any camera method:

```python
stack.controls.insert(0, camera)
stack.update()
await asyncio.sleep(0.3)            # let Flutter finish mounting next frame
cameras = await camera.get_available_cameras()
```

> Verified working reference: `~/Coding/python_projects/flet-ncnn-test` uses exactly this pattern in its `_ensure_camera_in_stack()` (`stack.update()` + `sleep(0.3)`).

---

## 4. Trap 2: Correct dialog / snackbar API on 0.86.x ⚠️

On flet **0.86.4** the following do **not** exist (they raise `AttributeError`):
- ❌ `page.open(...)`
- ❌ `page.show_dialog(...)` / `page.pop_dialog(...)` (those belong to newer flet / the live docs)

**Correct (0.86.x)**: `SnackBar` and `AlertDialog` are `DialogControl`s with an `open` property. Append to `page.overlay`, then set `open=True`:

```python
def show_error(page, msg: str):
    snack = ft.SnackBar(ft.Text(msg), bgcolor=ft.Colors.RED_900)
    page.overlay.append(snack)
    snack.open = True
    page.update()

# AlertDialog (camera picker, etc.)
dlg = ft.AlertDialog(modal=True, title=ft.Text("Select Camera"), content=...)
page.overlay.append(dlg)
dlg.open = True
page.update()
# close:
dlg.open = False
page.update()
```

**Why this is the real cause of "click does nothing, not even an error" on Android**:
when `show_error` itself raises `AttributeError` inside a background task launched via `asyncio.create_task(...)`, the exception is **silently swallowed** by asyncio ("Task exception was never retrieved"). The user sees nothing, and the underlying camera error is never surfaced. You must display errors through a working API to make real device failures visible.

---

## 5. Trap 3: Do not invoke camera methods before removing the control ⚠️

**Root cause**: if shutdown first does `await camera.pause_preview()` (or `stop_image_stream()`) and then removes the Camera control from the page (unregistering its control id), the invoke response can arrive after the control is gone → the session's `handle_invoke_method_results` raises `Control with ID xx is not registered` → **the Web receive loop exits and the session freezes** (UI stops responding).

**Fix**: removing the Camera control disposes the CameraController (stopping the camera). So shutdown should do **no camera method calls** — only state / task cleanup:

```python
async def shutdown_camera(self):
    # state + task cleanup only; do NOT call camera.* methods here
    self.state.is_camera_on = False
    self.camera = None
    if self._capture_task is not None:
        self._capture_task.cancel()
        self._capture_task = None
    # the view then runs: stack.controls.remove(camera); stack.update()
```

> Note: `stop_detection()` triggered from a button (camera stays mounted, not removed) may safely call `stop_image_stream()`.

---

## 6. Surface Android errors via on_state_change

On Android, permission denials and init failures usually arrive only through `CameraStateEvent.error_description` — they do **not** raise from `get_available_cameras()` / `initialize()`. Wire it up:

```python
camera.on_state_change = on_state_change

def on_state_change(e: fc.CameraStateEvent):
    if e.has_error:
        show_error(page, f"Camera error: {e.error_description}")
```

---

## 7. On-device debugging

- **Fast iteration**: `uv run flet debug android` — no APK rebuild needed; device `print()` output streams back to the console.
- **APK**: `uv run flet build apk -v`, install, then filter `adb logcat` for the app's `print()` breadcrumbs.
- Add prints at the key steps (entered → camera count → initialize started/result → any exception) to turn silent failures into visible logs.
- Runnable skeleton: `examples/21_flet_camera_mobile.py`.
