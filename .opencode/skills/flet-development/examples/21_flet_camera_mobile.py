"""
Minimal runnable flet-camera (mobile / web) example — verified on flet 0.86.4.

Key points:
- After adding the Camera control to a Stack, must `await asyncio.sleep(0.3)` before
  calling any camera method (mount race; otherwise the invoke hangs forever and the
  app appears to "do nothing").
- Show errors/snackbars with `page.overlay.append(...)` + `open=True`
  (`page.open` and `page.show_dialog` do NOT exist in 0.86.x).
- To stop the camera, just remove the control from the page — do NOT call
  `pause_preview()` right before removal (triggers "Control not registered" crash).
- Declare `android.permission.CAMERA` / `android.permission.RECORD_AUDIO` in
  pyproject.toml for Android builds.
- Wire `on_state_change` to catch Android permission/init errors (they do not raise
  from `get_available_cameras`).

Run:
    flet run            # desktop
    flet run --web      # browser
    flet debug android  # fast on-device iteration
"""

import asyncio

import flet as ft
import flet_camera as fc


def show_error(page: ft.Page, msg: str):
    snack = ft.SnackBar(ft.Text(msg), bgcolor=ft.Colors.RED_900)
    page.overlay.append(snack)
    snack.open = True
    page.update()


async def main(page: ft.Page):
    status = ft.Text("Camera off", size=14)
    start_btn = ft.FilledTonalButton(content=ft.Text("Start Camera"))

    camera: fc.Camera | None = None
    stack = ft.Stack([], expand=True)

    def on_state_change(e: fc.CameraStateEvent):
        if e.has_error:
            show_error(page, f"Camera error: {e.error_description}")

    async def toggle(e):
        nonlocal camera
        if camera is not None:
            stack.controls.remove(camera)  # 直接移除即停止相机
            stack.update()
            camera = None
            start_btn.content = ft.Text("Start Camera")
            status.value = "Camera off"
            page.update()
            return

        camera = fc.Camera(expand=True, preview_enabled=True)
        camera.on_state_change = on_state_change
        stack.controls.insert(0, camera)
        stack.update()
        status.value = "Starting camera..."
        page.update()

        await asyncio.sleep(0.3)  # 等 Flutter 完成挂载，避免 invoke 永久挂起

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
            stack.controls.remove(camera)
            stack.update()
            camera = None
            status.value = "Camera off"
            page.update()
            return

        status.value = "Camera on"
        start_btn.content = ft.Text("Stop Camera")
        page.update()

    start_btn.on_click = toggle

    page.add(
        ft.SafeArea(
            content=ft.Column(
                [
                    ft.Container(content=stack, expand=True),
                    ft.Row([start_btn]),
                    status,
                ],
                spacing=8,
            )
        )
    )


ft.run(main)
