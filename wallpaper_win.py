import ctypes
from ctypes import wintypes
user32 = ctypes.windll.user32
# Win32 POINT structure for cursor screen coordinates.
class POINT(ctypes.Structure):
    _fields_ = [("x", ctypes.c_long), ("y", ctypes.c_long)]
# Spawns a WorkerW layer behind desktop icons and parents the Pygame window to it.
def attach_to_desktop(hwnd):
    progman = user32.FindWindowW("Progman", None)
    user32.SendMessageTimeoutW(progman, 0x052C, 0, 0, 0, 1000, ctypes.byref(ctypes.c_ulong()))
    workerw = ctypes.c_void_p(0)
    def enum_windows_proc(top_handle, lparam):
        p = user32.FindWindowExW(top_handle, 0, "SHELLDLL_DefView", None)
        if p != 0:
            workerw.value = user32.FindWindowExW(0, top_handle, "WorkerW", None)
        return True
    WNDENUMPROC = ctypes.WINFUNCTYPE(ctypes.c_bool, wintypes.HWND, wintypes.LPARAM)
    user32.EnumWindows(WNDENUMPROC(enum_windows_proc), 0)
    if workerw.value:
        user32.SetParent(hwnd, workerw.value)
        return True
    return False
# Finds SHELLDLL_DefView across WorkerW windows and toggles desktop icon visibility.
def toggle_desktop_icons():
    def_view = ctypes.c_void_p(0)
    def enum_proc(top_handle, lparam):
        p = user32.FindWindowExW(top_handle, 0, "SHELLDLL_DefView", None)
        if p != 0:
            def_view.value = p
            return False
        return True
    WNDENUMPROC = ctypes.WINFUNCTYPE(ctypes.c_bool, wintypes.HWND, wintypes.LPARAM)
    user32.EnumWindows(WNDENUMPROC(enum_proc), 0)
    # 0x0111 = WM_COMMAND, 0x7402 = Toggle Desktop Icons command ID
    if def_view.value:
        user32.SendMessageW(def_view.value, 0x0111, 0x7402, 0)
# Polls global cursor coordinates and left mouse button state without window focus.
def get_global_mouse():
    pt = POINT()
    user32.GetCursorPos(ctypes.byref(pt))
    clicked = bool(user32.GetAsyncKeyState(0x01) & 0x8000)
    return pt.x, pt.y, clicked
# Checks if a virtual key code was pressed globally since the last poll.
def is_vk_pressed(vk_code):
    return bool(user32.GetAsyncKeyState(vk_code) & 0x0001)