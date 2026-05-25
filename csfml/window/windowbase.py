import ctypes

from .event import sfEvent
from .types import (
	sfWindowBase,
	sfCursor
)
from .videomode import sfVideoMode
from .windowhandle import sfWindowHandle

from ..loader import Loader
from ..system.vector2 import (
	sfVector2i,
	sfVector2u
)


class sfWindowStyle:
	sfNone         = 0			# No border / title bar (this flag and all others are mutually exclusive)
	sfTitlebar     = 1 << 0		# Title bar + fixed border
	sfResize       = 1 << 1		# Titlebar + resizable border + maximize button
	sfClose        = 1 << 2		# Titlebar + close button
	sfFullscreen   = 1 << 3		# Fullscreen mode (this flag and all others are mutually exclusive)
	sfDefaultStyle = sfTitlebar | sfResize | sfClose	# Default window style


Loader.WINDOW.sfWindowBase_create.restype = ctypes.POINTER(sfWindowBase)
Loader.WINDOW.sfWindowBase_create.argtypes = [sfVideoMode, ctypes.c_char_p, ctypes.c_uint32]

def sfWindowBase_create(mode, title, style):	
	'''
	Args:
        mode: sfVideoMode
		title: ctypes.c_char_p
		style: ctypes.c_uint32
	Returns:
		ctypes.POINTER(sfWindowBase)
	'''
	return Loader.WINDOW.sfWindowBase_create(mode, title, style)


Loader.WINDOW.sfWindowBase_createUnicode.restype = ctypes.POINTER(sfWindowBase)
Loader.WINDOW.sfWindowBase_createUnicode.argtypes = [sfVideoMode, ctypes.POINTER(ctypes.c_uint32), ctypes.c_uint32]

def sfWindowBase_createUnicode(mode, title, style):	
	'''
	Args:
        mode: sfVideoMode
		title: ctypes.POINTER(ctypes.c_uint32)
		style: ctypes.c_uint32
	Returns:
		ctypes.POINTER(sfWindowBase)
	'''
	return Loader.WINDOW.sfWindowBase_createUnicode(mode, title, style)


Loader.WINDOW.sfWindowBase_createFromHandle.restype = ctypes.POINTER(sfWindowBase)
Loader.WINDOW.sfWindowBase_createFromHandle.argtypes = [sfWindowHandle]

def sfWindowBase_createFromHandle(handle):	
	'''
	Args:
		handle: sfWindowHandle
	Returns:
		ctypes.POINTER(sfWindowBase)
	'''
	return Loader.WINDOW.sfWindowBase_createFromHandle(handle)


Loader.WINDOW.sfWindowBase_destroy.restype = None
Loader.WINDOW.sfWindowBase_destroy.argtypes = [ctypes.POINTER(sfWindowBase)]

def sfWindowBase_destroy(windowBase):	
	'''
	Args:
		windowBase: ctypes.POINTER(sfWindowBase)
	Returns:
		None
	'''
	return Loader.WINDOW.sfWindowBase_destroy(windowBase)


Loader.WINDOW.sfWindowBase_close.restype = None
Loader.WINDOW.sfWindowBase_close.argtypes = [ctypes.POINTER(sfWindowBase)]

def sfWindowBase_close(windowBase):	
	'''
	Args:
		windowBase: ctypes.POINTER(sfWindowBase)
	Returns:
		None
	'''
	return Loader.WINDOW.sfWindowBase_close(windowBase)


Loader.WINDOW.sfWindowBase_isOpen.restype = ctypes.c_int
Loader.WINDOW.sfWindowBase_isOpen.argtypes = [ctypes.POINTER(sfWindowBase)]

def sfWindowBase_isOpen(windowBase):	
	'''
	Args:
		windowBase: ctypes.POINTER(sfWindowBase)
	Returns:
		ctypes.c_int
	'''
	return Loader.WINDOW.sfWindowBase_isOpen(windowBase)


Loader.WINDOW.sfWindowBase_pollEvent.restype = ctypes.c_int
Loader.WINDOW.sfWindowBase_pollEvent.argtypes = [ctypes.POINTER(sfWindowBase), ctypes.POINTER(sfEvent)]

def sfWindowBase_pollEvent(windowBase, event):	
	'''
	Args:
		windowBase: ctypes.POINTER(sfWindowBase)
		event: ctypes.POINTER(sfEvent)
	Returns:
		ctypes.c_int
	'''
	return Loader.WINDOW.sfWindowBase_pollEvent(windowBase, event)


Loader.WINDOW.sfWindowBase_waitEvent.restype = ctypes.c_int
Loader.WINDOW.sfWindowBase_waitEvent.argtypes = [ctypes.POINTER(sfWindowBase), ctypes.POINTER(sfEvent)]

def sfWindowBase_waitEvent(windowBase, event):	
	'''
	Args:
		windowBase: ctypes.POINTER(sfWindowBase)
		event: ctypes.POINTER(sfEvent)
	Returns:
		ctypes.c_int
	'''
	return Loader.WINDOW.sfWindowBase_waitEvent(windowBase, event)


Loader.WINDOW.sfWindowBase_getPosition.restype = sfVector2i
Loader.WINDOW.sfWindowBase_getPosition.argtypes = [ctypes.POINTER(sfWindowBase)]

def sfWindowBase_getPosition(windowBase):	
	'''
	Args:
		windowBase: ctypes.POINTER(sfWindowBase)
	Returns:
		sfVector2i
	'''
	return Loader.WINDOW.sfWindowBase_getPosition(windowBase)


Loader.WINDOW.sfWindowBase_setPosition.restype = None
Loader.WINDOW.sfWindowBase_setPosition.argtypes = [ctypes.POINTER(sfWindowBase), sfVector2i]

def sfWindowBase_setPosition(windowBase, position):	
	'''
	Args:
		windowBase: ctypes.POINTER(sfWindowBase)
		position: sfVector2i
	Returns:
		None
	'''
	return Loader.WINDOW.sfWindowBase_setPosition(windowBase, position)


Loader.WINDOW.sfWindowBase_getSize.restype = sfVector2u
Loader.WINDOW.sfWindowBase_getSize.argtypes = [ctypes.POINTER(sfWindowBase)]

def sfWindowBase_getSize(windowBase):	
	'''
	Args:
		windowBase: ctypes.POINTER(sfWindowBase)
	Returns:
		sfVector2u
	'''
	return Loader.WINDOW.sfWindowBase_getSize(windowBase)


Loader.WINDOW.sfWindowBase_setSize.restype = None
Loader.WINDOW.sfWindowBase_setSize.argtypes = [ctypes.POINTER(sfWindowBase), sfVector2u]

def sfWindowBase_setSize(windowBase, size):	
	'''
	Args:
		windowBase: ctypes.POINTER(sfWindowBase)
		size: sfVector2u
	Returns:
		None
	'''
	return Loader.WINDOW.sfWindowBase_setSize(windowBase, size)


Loader.WINDOW.sfWindowBase_setTitle.restype = None
Loader.WINDOW.sfWindowBase_setTitle.argtypes = [ctypes.POINTER(sfWindowBase), ctypes.c_char_p]

def sfWindowBase_setTitle(windowBase, title):	
	'''
	Args:
		windowBase: ctypes.POINTER(sfWindowBase)
		title: ctypes.c_char_p
	Returns:
		None
	'''
	return Loader.WINDOW.sfWindowBase_setTitle(windowBase, title)


Loader.WINDOW.sfWindowBase_setUnicodeTitle.restype = None
Loader.WINDOW.sfWindowBase_setUnicodeTitle.argtypes = [ctypes.POINTER(sfWindowBase), ctypes.POINTER(ctypes.c_uint32)]

def sfWindowBase_setUnicodeTitle(windowBase, title):	
	'''
	Args:
		windowBase: ctypes.POINTER(sfWindowBase)
		title: ctypes.POINTER(ctypes.c_uint32)
	Returns:
		None
	'''
	return Loader.WINDOW.sfWindowBase_setUnicodeTitle(windowBase, title)


Loader.WINDOW.sfWindowBase_setIcon.restype = None
Loader.WINDOW.sfWindowBase_setIcon.argtypes = [ctypes.POINTER(sfWindowBase), ctypes.c_uint, ctypes.c_uint, ctypes.POINTER(ctypes.c_uint8)]

def sfWindowBase_setIcon(windowBase, width, height, pixels):	
	'''
	Args:
		windowBase: ctypes.POINTER(sfWindowBase)
        width: ctypes.c_uint
		height: ctypes.c_uint
		pixels: ctypes.POINTER(ctypes.c_uint8)
	Returns:
		None
	'''
	return Loader.WINDOW.sfWindowBase_setIcon(windowBase, width, height, pixels)


Loader.WINDOW.sfWindowBase_setVisible.restype = None
Loader.WINDOW.sfWindowBase_setVisible.argtypes = [ctypes.POINTER(sfWindowBase), ctypes.c_int]

def sfWindowBase_setVisible(windowBase, visible):	
	'''
	Args:
		windowBase: ctypes.POINTER(sfWindowBase)
		visible: ctypes.c_int
	Returns:
		None
	'''
	return Loader.WINDOW.sfWindowBase_setVisible(windowBase, visible)


Loader.WINDOW.sfWindowBase_setMouseCursorVisible.restype = None
Loader.WINDOW.sfWindowBase_setMouseCursorVisible.argtypes = [ctypes.POINTER(sfWindowBase), ctypes.c_int]

def sfWindowBase_setMouseCursorVisible(windowBase, visible):	
	'''
	Args:
		windowBase: ctypes.POINTER(sfWindowBase)
		visible: ctypes.c_int
	Returns:
		None
	'''
	return Loader.WINDOW.sfWindowBase_setMouseCursorVisible(windowBase, visible)


Loader.WINDOW.sfWindowBase_setMouseCursorGrabbed.restype = None
Loader.WINDOW.sfWindowBase_setMouseCursorGrabbed.argtypes = [ctypes.POINTER(sfWindowBase), ctypes.c_int]

def sfWindowBase_setMouseCursorGrabbed(windowBase, grabbed):	
	'''
	Args:
		windowBase: ctypes.POINTER(sfWindowBase)
		grabbed: ctypes.c_int
	Returns:
		None
	'''
	return Loader.WINDOW.sfWindowBase_setMouseCursorGrabbed(windowBase, grabbed)


Loader.WINDOW.sfWindowBase_setMouseCursor.restype = None
Loader.WINDOW.sfWindowBase_setMouseCursor.argtypes = [ctypes.POINTER(sfWindowBase), ctypes.POINTER(sfCursor)]

def sfWindowBase_setMouseCursor(windowBase, cursor):	
	'''
	Args:
        windowBase: ctypes.POINTER(sfWindowBase),
		cursor: ctypes.POINTER(sfCursor)
	Returns:
		None
	'''
	return Loader.WINDOW.sfWindowBase_setMouseCursor(cursor, windowBase)


Loader.WINDOW.sfWindowBase_setKeyRepeatEnabled.restype = None
Loader.WINDOW.sfWindowBase_setKeyRepeatEnabled.argtypes = [ctypes.POINTER(sfWindowBase), ctypes.c_int]

def sfWindowBase_setKeyRepeatEnabled(windowBase, enabled):	
	'''
	Args:
		windowBase: ctypes.POINTER(sfWindowBase)
		enabled: ctypes.c_int
	Returns:
		None
	'''
	return Loader.WINDOW.sfWindowBase_setKeyRepeatEnabled(windowBase, enabled)


Loader.WINDOW.sfWindowBase_setJoystickThreshold.restype = None
Loader.WINDOW.sfWindowBase_setJoystickThreshold.argtypes = [ctypes.POINTER(sfWindowBase), ctypes.c_float]

def sfWindowBase_setJoystickThreshold(windowBase, threshold):	
	'''
	Args:
        windowBase: ctypes.POINTER(sfWindowBase)
		threshold: ctypes.c_float
	Returns:
		None
	'''
	return Loader.WINDOW.sfWindowBase_setJoystickThreshold(windowBase, threshold)


Loader.WINDOW.sfWindowBase_requestFocus.restype = None
Loader.WINDOW.sfWindowBase_requestFocus.argtypes = [ctypes.POINTER(sfWindowBase)]

def sfWindowBase_requestFocus(windowBase):	
	'''
	Args:
		windowBase: ctypes.POINTER(sfWindowBase)
	Returns:
		None
	'''
	return Loader.WINDOW.sfWindowBase_requestFocus(windowBase)


Loader.WINDOW.sfWindowBase_hasFocus.restype = ctypes.c_int
Loader.WINDOW.sfWindowBase_hasFocus.argtypes = [ctypes.POINTER(sfWindowBase)]

def sfWindowBase_hasFocus(windowBase):	
	'''
	Args:
		windowBase: ctypes.POINTER(sfWindowBase)
	Returns:
		ctypes.c_int
	'''
	return Loader.WINDOW.sfWindowBase_hasFocus(windowBase)


Loader.WINDOW.sfWindowBase_getSystemHandle.restype = sfWindowHandle
Loader.WINDOW.sfWindowBase_getSystemHandle.argtypes = [ctypes.POINTER(sfWindowBase)]

def sfWindowBase_getSystemHandle(windowBase):	
	'''
	Args:
		windowBase: ctypes.POINTER(sfWindowBase)
	Returns:
		sfWindowHandle
	'''
	return Loader.WINDOW.sfWindowBase_getSystemHandle(windowBase)

