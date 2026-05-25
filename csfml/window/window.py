import ctypes

from .event import sfEvent
from .types import (
	sfWindow,
	sfCursor
)
from .videomode import sfVideoMode
from .windowhandle import sfWindowHandle

from ..loader import Loader
from ..system.vector2 import (
	sfVector2i,
	sfVector2u
)


class sfContextAttribute:
	sfContextDefault = 0          # Non-debug, compatibility context
	sfContextCore    = 1 << 0     # Core attribute
	sfContextDebug   = 1 << 2      # Debug attribute


class sfContextSettings(ctypes.Structure):
	_fields_ = [
		("depthBits", ctypes.c_uint),		 
		("stencilBits", ctypes.c_uint),	   
		("antialiasingLevel", ctypes.c_uint), 
		("majorVersion", ctypes.c_uint),	  
		("minorVersion", ctypes.c_uint),	  
		("attributeFlags", ctypes.c_uint32),  
		("sRgbCapable", ctypes.c_int),	
	]


def sfContextSettings_create(
	depthBits=0,
	stencilBits=0,
	antialiasingLevel=0,
	majorVersion=1,
	minorVersion=1,
	attributeFlags=sfContextAttribute.sfContextDefault,
	sRgbCapable=0
):
	'''
	Args:
		depthBits: ctypes.c_uint
		stencilBits: ctypes.c_uint
		antialiasingLevel: ctypes.c_uint
		majorVersion: ctypes.c_uint
		minorVersion: ctypes.c_uint
		attributeFlags: ctypes.c_uint
		sRgbCapable: ctypes.c_int
	Returns:
		sfContextSettings
	'''
	settings = sfContextSettings()
	settings.depthBits = depthBits
	settings.stencilBits = stencilBits
	settings.antialiasingLevel = antialiasingLevel
	settings.majorVersion = majorVersion
	settings.minorVersion = minorVersion
	settings.attributeFlags = attributeFlags
	settings.sRgbCapable = sRgbCapable
	return settings


Loader.WINDOW.sfWindow_create.restype = ctypes.POINTER(sfWindow)
Loader.WINDOW.sfWindow_create.argtypes = [sfVideoMode, ctypes.c_char_p, ctypes.c_uint32, ctypes.POINTER(sfContextSettings)]

def sfWindow_create(mode, title, style, settings):
	'''
	Args:
		mode: sfVideoMode
		title: ctypes.c_char_p
		style: ctypes.c_uint32
		settings: ctypes.POINTER(sfContextSettings)
	Returns:
		ctypes.POINTER(sfWindow)
	'''
	return Loader.WINDOW.sfWindow_create(mode, title, style, settings)


Loader.WINDOW.sfWindow_createUnicode.restype = ctypes.POINTER(sfWindow)
Loader.WINDOW.sfWindow_createUnicode.argtypes = [sfVideoMode, ctypes.POINTER(ctypes.c_uint32), ctypes.c_uint32, ctypes.POINTER(sfContextSettings)]

def sfWindow_createUnicode(mode, title, style, settings):	
	'''
	Args:
		mode: sfVideoMode
		title: ctypes.POINTER(ctypes.c_uint32)
		style: ctypes.c_uint32
		settings: ctypes.POINTER(sfContextSettings)
	Returns:
		ctypes.POINTER(sfWindow)
	'''
	return Loader.WINDOW.sfWindow_createUnicode(mode, title, style, settings)


Loader.WINDOW.sfWindow_createFromHandle.restype = ctypes.POINTER(sfWindow)
Loader.WINDOW.sfWindow_createFromHandle.argtypes = [sfWindowHandle, ctypes.POINTER(sfContextSettings)]

def sfWindow_createFromHandle(handle, settings):	
	'''
	Args:
		handle: sfWindowHandle
		settings: ctypes.POINTER(sfContextSettings)
	Returns:
		ctypes.POINTER(sfWindow)
	'''
	return Loader.WINDOW.sfWindow_createFromHandle(handle, settings)


Loader.WINDOW.sfWindow_destroy.restype = None
Loader.WINDOW.sfWindow_destroy.argtypes = [ctypes.POINTER(sfWindow)]

def sfWindow_destroy(window):	
	'''
	Args:
		window: ctypes.POINTER(sfWindow)
	Returns:
		None
	'''
	return Loader.WINDOW.sfWindow_destroy(window)


Loader.WINDOW.sfWindow_close.restype = None
Loader.WINDOW.sfWindow_close.argtypes = [ctypes.POINTER(sfWindow)]

def sfWindow_close(window):	
	'''
	Args:
		window: ctypes.POINTER(sfWindow)
	Returns:
		None
	'''
	return Loader.WINDOW.sfWindow_close(window)


Loader.WINDOW.sfWindow_isOpen.restype = ctypes.c_int
Loader.WINDOW.sfWindow_isOpen.argtypes = [ctypes.POINTER(sfWindow)]

def sfWindow_isOpen(window):	
	'''
	Args:
		window: ctypes.POINTER(sfWindow)
	Returns:
		ctypes.c_int
	'''
	return Loader.WINDOW.sfWindow_isOpen(window)


Loader.WINDOW.sfWindow_getSettings.restype = sfContextSettings
Loader.WINDOW.sfWindow_getSettings.argtypes = [ctypes.POINTER(sfWindow)]

def sfWindow_getSettings(window):	
	'''
	Args:
		window: ctypes.POINTER(sfWindow)
	Returns:
		sfContextSettings
	'''
	return Loader.WINDOW.sfWindow_getSettings(window)


Loader.WINDOW.sfWindow_pollEvent.restype = ctypes.c_int
Loader.WINDOW.sfWindow_pollEvent.argtypes = [ctypes.POINTER(sfWindow), ctypes.POINTER(sfEvent)]

def sfWindow_pollEvent(window, event):	
	'''
	Args:
		window: ctypes.POINTER(sfWindow)
		event: ctypes.POINTER(sfEvent)
	Returns:
		ctypes.c_int
	'''
	return Loader.WINDOW.sfWindow_pollEvent(window, event)


Loader.WINDOW.sfWindow_waitEvent.restype = ctypes.c_int
Loader.WINDOW.sfWindow_waitEvent.argtypes = [ctypes.POINTER(sfWindow), ctypes.POINTER(sfEvent)]

def sfWindow_waitEvent(window, event):	
	'''
	Args:
		window: ctypes.POINTER(sfWindow)
		event: ctypes.POINTER(sfEvent)
	Returns:
		ctypes.c_int
	'''
	return Loader.WINDOW.sfWindow_waitEvent(window, event)


Loader.WINDOW.sfWindow_getPosition.restype = sfVector2i
Loader.WINDOW.sfWindow_getPosition.argtypes = [ctypes.POINTER(sfWindow)]

def sfWindow_getPosition(window):	
	'''
	Args:
		window: ctypes.POINTER(sfWindow)
	Returns:
		sfVector2i
	'''
	return Loader.WINDOW.sfWindow_getPosition(window)


Loader.WINDOW.sfWindow_setPosition.restype = None
Loader.WINDOW.sfWindow_setPosition.argtypes = [sfVector2i, ctypes.POINTER(sfWindow)]

def sfWindow_setPosition(window, position):	
	'''
	Args:
		window: ctypes.POINTER(sfWindow)
		position: sfVector2i
	Returns:
		None
	'''
	return Loader.WINDOW.sfWindow_setPosition(window, position)


Loader.WINDOW.sfWindow_getSize.restype = sfVector2u
Loader.WINDOW.sfWindow_getSize.argtypes = [ctypes.POINTER(sfWindow)]

def sfWindow_getSize(window):	
	'''
	Args:
		window: ctypes.POINTER(sfWindow)
	Returns:
		sfVector2u
	'''
	return Loader.WINDOW.sfWindow_getSize(window)


Loader.WINDOW.sfWindow_setSize.restype = None
Loader.WINDOW.sfWindow_setSize.argtypes = [ctypes.POINTER(sfWindow), sfVector2u]

def sfWindow_setSize(window, size):	
	'''
	Args:
		window: ctypes.POINTER(sfWindow)
		size: sfVector2u
	Returns:
		None
	'''
	return Loader.WINDOW.sfWindow_setSize(window, size)


Loader.WINDOW.sfWindow_setTitle.restype = None
Loader.WINDOW.sfWindow_setTitle.argtypes = [ctypes.POINTER(sfWindow), ctypes.c_char_p]

def sfWindow_setTitle(window, title):	
	'''
	Args:
		window: ctypes.POINTER(sfWindow)
		title: ctypes.c_char_p
	Returns:
		None
	'''
	return Loader.WINDOW.sfWindow_setTitle(window, title)


Loader.WINDOW.sfWindow_setUnicodeTitle.restype = None
Loader.WINDOW.sfWindow_setUnicodeTitle.argtypes = [ctypes.POINTER(sfWindow), ctypes.POINTER(ctypes.c_uint32)]

def sfWindow_setUnicodeTitle(window, title):	
	'''
	Args:
		window: ctypes.POINTER(sfWindow)
		title: ctypes.POINTER(ctypes.c_uint32)
	Returns:
		None
	'''
	return Loader.WINDOW.sfWindow_setUnicodeTitle(window, title)


Loader.WINDOW.sfWindow_setIcon.restype = None
Loader.WINDOW.sfWindow_setIcon.argtypes = [ctypes.POINTER(sfWindow), ctypes.c_uint, ctypes.c_uint, ctypes.POINTER(ctypes.c_uint8)]

def sfWindow_setIcon(window, width, height, pixels):	
	'''
	Args:
		window: ctypes.POINTER(sfWindow)
		width: ctypes.c_uint
		height: ctypes.c_uint
		pixels: ctypes.POINTER(ctypes.c_uint8)
	Returns:
		None
	'''
	return Loader.WINDOW.sfWindow_setIcon(window, width, height, pixels)


Loader.WINDOW.sfWindow_setVisible.restype = None
Loader.WINDOW.sfWindow_setVisible.argtypes = [ctypes.POINTER(sfWindow), ctypes.c_int]

def sfWindow_setVisible(window, visible):	
	'''
	Args:
		window: ctypes.POINTER(sfWindow)
		visible: ctypes.c_int
	Returns:
		None
	'''
	return Loader.WINDOW.sfWindow_setVisible(window, visible)


Loader.WINDOW.sfWindow_setVerticalSyncEnabled.restype = None
Loader.WINDOW.sfWindow_setVerticalSyncEnabled.argtypes = [ctypes.POINTER(sfWindow), ctypes.c_int]

def sfWindow_setVerticalSyncEnabled(window, enabled):	
	'''
	Args:
		window: ctypes.POINTER(sfWindow)
		enabled: ctypes.c_int
	Returns:
		None
	'''
	return Loader.WINDOW.sfWindow_setVerticalSyncEnabled(window, enabled)


Loader.WINDOW.sfWindow_setMouseCursorVisible.restype = None
Loader.WINDOW.sfWindow_setMouseCursorVisible.argtypes = [ctypes.POINTER(sfWindow), ctypes.c_int]

def sfWindow_setMouseCursorVisible(window, visible):	
	'''
	Args:
		window: ctypes.POINTER(sfWindow)
		visible: ctypes.c_int
	Returns:
		None
	'''
	return Loader.WINDOW.sfWindow_setMouseCursorVisible(window, visible)


Loader.WINDOW.sfWindow_setMouseCursorGrabbed.restype = None
Loader.WINDOW.sfWindow_setMouseCursorGrabbed.argtypes = [ctypes.POINTER(sfWindow), ctypes.c_int]

def sfWindow_setMouseCursorGrabbed(window, grabbed):	
	'''
	Args:
		window: ctypes.POINTER(sfWindow)
		grabbed: ctypes.c_int
	Returns:
		None
	'''
	return Loader.WINDOW.sfWindow_setMouseCursorGrabbed(window, grabbed)


Loader.WINDOW.sfWindow_setMouseCursor.restype = None
Loader.WINDOW.sfWindow_setMouseCursor.argtypes = [ctypes.POINTER(sfWindow), ctypes.POINTER(sfCursor)]

def sfWindow_setMouseCursor(window, cursor):	
	'''
	Args:
		window: ctypes.POINTER(sfWindow)
		cursor: ctypes.POINTER(sfCursor)
	Returns:
		None
	'''
	return Loader.WINDOW.sfWindow_setMouseCursor(window, cursor)


Loader.WINDOW.sfWindow_setKeyRepeatEnabled.restype = None
Loader.WINDOW.sfWindow_setKeyRepeatEnabled.argtypes = [ctypes.POINTER(sfWindow), ctypes.c_int]

def sfWindow_setKeyRepeatEnabled(window, enabled):	
	'''
	Args:
		window: ctypes.POINTER(sfWindow)
		enabled: ctypes.c_int
	Returns:
		None
	'''
	return Loader.WINDOW.sfWindow_setKeyRepeatEnabled(window, enabled)


Loader.WINDOW.sfWindow_setFramerateLimit.restype = None
Loader.WINDOW.sfWindow_setFramerateLimit.argtypes = [ctypes.POINTER(sfWindow), ctypes.c_uint]

def sfWindow_setFramerateLimit(window, limit):	
	'''
	Args:
		window: ctypes.POINTER(sfWindow)
		limit: ctypes.c_uint
	Returns:
		None
	'''
	return Loader.WINDOW.sfWindow_setFramerateLimit(window, limit)


Loader.WINDOW.sfWindow_setJoystickThreshold.restype = None
Loader.WINDOW.sfWindow_setJoystickThreshold.argtypes = [ctypes.POINTER(sfWindow), ctypes.c_float]

def sfWindow_setJoystickThreshold(window, threshold):	
	'''
	Args:
		window: ctypes.POINTER(sfWindow)
		threshold: ctypes.c_float
	Returns:
		None
	'''
	return Loader.WINDOW.sfWindow_setJoystickThreshold(window, threshold)


Loader.WINDOW.sfWindow_setActive.restype = ctypes.c_int
Loader.WINDOW.sfWindow_setActive.argtypes = [ctypes.POINTER(sfWindow), ctypes.c_int]

def sfWindow_setActive(window, active):	
	'''
	Args:
		window: ctypes.POINTER(sfWindow)
		active: ctypes.c_int
	Returns:
		ctypes.c_int
	'''
	return Loader.WINDOW.sfWindow_setActive(window, active)


Loader.WINDOW.sfWindow_requestFocus.restype = None
Loader.WINDOW.sfWindow_requestFocus.argtypes = [ctypes.POINTER(sfWindow)]

def sfWindow_requestFocus(window):	
	'''
	Args:
		window: ctypes.POINTER(sfWindow)
	Returns:
		None
	'''
	return Loader.WINDOW.sfWindow_requestFocus(window)


Loader.WINDOW.sfWindow_hasFocus.restype = ctypes.c_int
Loader.WINDOW.sfWindow_hasFocus.argtypes = [ctypes.POINTER(sfWindow)]

def sfWindow_hasFocus(window):	
	'''
	Args:
		window: ctypes.POINTER(sfWindow)
	Returns:
		ctypes.c_int
	'''
	return Loader.WINDOW.sfWindow_hasFocus(window)


Loader.WINDOW.sfWindow_display.restype = None
Loader.WINDOW.sfWindow_display.argtypes = [ctypes.POINTER(sfWindow)]

def sfWindow_display(window):	
	'''
	Args:
		window: ctypes.POINTER(sfWindow)
	Returns:
		None
	'''
	return Loader.WINDOW.sfWindow_display(window)


Loader.WINDOW.sfWindow_getSystemHandle.restype = sfWindowHandle
Loader.WINDOW.sfWindow_getSystemHandle.argtypes = [ctypes.POINTER(sfWindow)]

def sfWindow_getSystemHandle(window):	
	'''
	Args:
		window: ctypes.POINTER(sfWindow)
	Returns:
		sfWindowHandle
	'''
	return Loader.WINDOW.sfWindow_getSystemHandle(window)
