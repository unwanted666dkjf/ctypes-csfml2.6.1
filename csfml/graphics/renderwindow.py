import ctypes

from .types import (
	sfRectangleShape,
	sfRenderTexture,
	sfRenderWindow,
	sfCircleShape,
	sfConvexShape,
	sfVertexBuffer,
	sfVertexArray,
	sfSprite,
	sfImage,
	sfShape,
	sfText,
	sfView
)
from .rect import sfIntRect
from .color import sfColor
from .vertex import sfVertex
from .renderstates import sfRenderStates

from ..loader import Loader

from ..window.event import sfEvent
from ..window.types import sfCursor
from ..window.videomode import sfVideoMode
from ..window.window import sfContextSettings
from ..window.windowhandle import sfWindowHandle

from ..system.vector2 import (
	sfVector2f,
	sfVector2i,
	sfVector2u
)


Loader.GRAPHICS.sfRenderWindow_create.restype = ctypes.POINTER(sfRenderWindow)
Loader.GRAPHICS.sfRenderWindow_create.argtypes = [sfVideoMode, ctypes.c_char_p, ctypes.c_uint32, ctypes.POINTER(sfContextSettings)]

def sfRenderWindow_create(mode, title, style, settings):	
	'''
	Args:
		mode: sfVideoMode
		title: ctypes.c_char_p
		style: ctypes.c_uint32
		settings: ctypes.POINTER(sfContextSettings)
	Returns:
		ctypes.POINTER(sfRenderWindow)
	'''
	return Loader.GRAPHICS.sfRenderWindow_create(mode, title, style, settings)


Loader.GRAPHICS.sfRenderWindow_createUnicode.restype = ctypes.POINTER(sfRenderWindow)
Loader.GRAPHICS.sfRenderWindow_createUnicode.argtypes = [sfVideoMode, ctypes.POINTER(ctypes.c_uint32), ctypes.c_uint32, ctypes.POINTER(sfContextSettings)]

def sfRenderWindow_createUnicode(mode, title, style, settings):	
	'''
	Args:
		mode: sfVideoMode
		title: ctypes.POINTER(ctypes.c_uint32)
		style: ctypes.c_uint32
		settings: ctypes.POINTER(sfContextSettings)
	Returns:
		ctypes.POINTER(sfRenderWindow)
	'''
	return Loader.GRAPHICS.sfRenderWindow_createUnicode(mode, title, style, settings)


Loader.GRAPHICS.sfRenderWindow_createFromHandle.restype = ctypes.POINTER(sfRenderWindow)
Loader.GRAPHICS.sfRenderWindow_createFromHandle.argtypes = [sfWindowHandle, ctypes.POINTER(sfContextSettings)]

def sfRenderWindow_createFromHandle(handle, settings):	
	'''
	Args:
		handle: sfWindowHandle
		settings: ctypes.POINTER(sfContextSettings)
	Returns:
		ctypes.POINTER(sfRenderWindow)
	'''
	return Loader.GRAPHICS.sfRenderWindow_createFromHandle(handle, settings)


Loader.GRAPHICS.sfRenderWindow_destroy.restype = None
Loader.GRAPHICS.sfRenderWindow_destroy.argtypes = [ctypes.POINTER(sfRenderWindow)]

def sfRenderWindow_destroy(renderWindow):	
	'''
	Args:
		renderWindow: ctypes.POINTER(sfRenderWindow)
	Returns:
		None
	'''
	return Loader.GRAPHICS.sfRenderWindow_destroy(renderWindow)


Loader.GRAPHICS.sfRenderWindow_close.restype = None
Loader.GRAPHICS.sfRenderWindow_close.argtypes = [ctypes.POINTER(sfRenderWindow)]

def sfRenderWindow_close(renderWindow):	
	'''
	Args:
		renderWindow: ctypes.POINTER(sfRenderWindow)
	Returns:
		None
	'''
	return Loader.GRAPHICS.sfRenderWindow_close(renderWindow)


Loader.GRAPHICS.sfRenderWindow_isOpen.restype = ctypes.c_int
Loader.GRAPHICS.sfRenderWindow_isOpen.argtypes = [ctypes.POINTER(sfRenderWindow)]

def sfRenderWindow_isOpen(renderWindow):	
	'''
	Args:
		renderWindow: ctypes.POINTER(sfRenderWindow)
	Returns:
		ctypes.c_int
	'''
	return Loader.GRAPHICS.sfRenderWindow_isOpen(renderWindow)


Loader.GRAPHICS.sfRenderWindow_getSettings.restype = sfContextSettings
Loader.GRAPHICS.sfRenderWindow_getSettings.argtypes = [ctypes.POINTER(sfRenderWindow)]

def sfRenderWindow_getSettings(renderWindow):	
	'''
	Args:
		renderWindow: ctypes.POINTER(sfRenderWindow)
	Returns:
		sfContextSettings
	'''
	return Loader.GRAPHICS.sfRenderWindow_getSettings(renderWindow)


Loader.GRAPHICS.sfRenderWindow_pollEvent.restype = ctypes.c_int
Loader.GRAPHICS.sfRenderWindow_pollEvent.argtypes = [ctypes.POINTER(sfRenderWindow), ctypes.POINTER(sfEvent)]

def sfRenderWindow_pollEvent(renderWindow, event):	
	'''
	Args:
		renderWindow: ctypes.POINTER(sfRenderWindow)
		event: ctypes.POINTER(sfEvent)
	Returns:
		ctypes.c_int
	'''
	return Loader.GRAPHICS.sfRenderWindow_pollEvent(renderWindow, event)


Loader.GRAPHICS.sfRenderWindow_waitEvent.restype = ctypes.c_int
Loader.GRAPHICS.sfRenderWindow_waitEvent.argtypes = [ctypes.POINTER(sfRenderWindow), ctypes.POINTER(sfEvent)]

def sfRenderWindow_waitEvent(renderWindow, event):	
	'''
	Args:
		renderWindow: ctypes.POINTER(sfRenderWindow)
		event: ctypes.POINTER(sfEvent)
	Returns:
		ctypes.c_int
	'''
	return Loader.GRAPHICS.sfRenderWindow_waitEvent(renderWindow, event)


Loader.GRAPHICS.sfRenderWindow_getPosition.restype = sfVector2i
Loader.GRAPHICS.sfRenderWindow_getPosition.argtypes = [ctypes.POINTER(sfRenderWindow)]

def sfRenderWindow_getPosition(renderWindow):	
	'''
	Args:
		renderWindow: ctypes.POINTER(sfRenderWindow)
	Returns:
		sfVector2i
	'''
	return Loader.GRAPHICS.sfRenderWindow_getPosition(renderWindow)


Loader.GRAPHICS.sfRenderWindow_setPosition.restype = None
Loader.GRAPHICS.sfRenderWindow_setPosition.argtypes = [ctypes.POINTER(sfRenderWindow), sfVector2i]

def sfRenderWindow_setPosition(renderWindow, position):	
	'''
	Args:
		renderWindow: ctypes.POINTER(sfRenderWindow)
		position: sfVector2i
	Returns:
		None
	'''
	return Loader.GRAPHICS.sfRenderWindow_setPosition(renderWindow, position)


Loader.GRAPHICS.sfRenderWindow_getSize.restype = sfVector2u
Loader.GRAPHICS.sfRenderWindow_getSize.argtypes = [ctypes.POINTER(sfRenderWindow)]

def sfRenderWindow_getSize(renderWindow):	
	'''
	Args:
		renderWindow: ctypes.POINTER(sfRenderWindow)
	Returns:
		sfVector2u
	'''
	return Loader.GRAPHICS.sfRenderWindow_getSize(renderWindow)


Loader.GRAPHICS.sfRenderWindow_isSrgb.restype = ctypes.c_int
Loader.GRAPHICS.sfRenderWindow_isSrgb.argtypes = [ctypes.POINTER(sfRenderWindow)]

def sfRenderWindow_isSrgb(renderWindow):	
	'''
	Args:
		renderWindow: ctypes.POINTER(sfRenderWindow)
	Returns:
		ctypes.c_int
	'''
	return Loader.GRAPHICS.sfRenderWindow_isSrgb(renderWindow)


Loader.GRAPHICS.sfRenderWindow_setSize.restype = None
Loader.GRAPHICS.sfRenderWindow_setSize.argtypes = [ctypes.POINTER(sfRenderWindow), sfVector2u]

def sfRenderWindow_setSize(renderWindow, size):	
	'''
	Args:
		renderWindow: ctypes.POINTER(sfRenderWindow)
		size: sfVector2u
	Returns:
		None
	'''
	return Loader.GRAPHICS.sfRenderWindow_setSize(renderWindow, size)


Loader.GRAPHICS.sfRenderWindow_setTitle.restype = None
Loader.GRAPHICS.sfRenderWindow_setTitle.argtypes = [ctypes.POINTER(sfRenderWindow), ctypes.c_char_p]

def sfRenderWindow_setTitle(renderWindow, title):	
	'''
	Args:
		renderWindow: ctypes.POINTER(sfRenderWindow)
		title: ctypes.c_char_p
	Returns:
		None
	'''
	return Loader.GRAPHICS.sfRenderWindow_setTitle(renderWindow, title)


Loader.GRAPHICS.sfRenderWindow_setUnicodeTitle.restype = None
Loader.GRAPHICS.sfRenderWindow_setUnicodeTitle.argtypes = [ctypes.POINTER(sfRenderWindow), ctypes.POINTER(ctypes.c_uint32)]

def sfRenderWindow_setUnicodeTitle(renderWindow, title):	
	'''
	Args:
		renderWindow: ctypes.POINTER(sfRenderWindow)
		title: ctypes.POINTER(ctypes.c_uint32)
	Returns:
		None
	'''
	return Loader.GRAPHICS.sfRenderWindow_setUnicodeTitle(renderWindow, title)


Loader.GRAPHICS.sfRenderWindow_setIcon.restype = None
Loader.GRAPHICS.sfRenderWindow_setIcon.argtypes = [ctypes.POINTER(sfRenderWindow), ctypes.c_uint, ctypes.c_uint, ctypes.POINTER(ctypes.c_uint8)]

def sfRenderWindow_setIcon(renderWindow, width, height, pixels):	
	'''
	Args:
		renderWindow: ctypes.POINTER(sfRenderWindow)
		width: ctypes.c_uint
		height: ctypes.c_uint
		pixels: ctypes.POINTER(ctypes.c_uint8)
	Returns:
		None
	'''
	return Loader.GRAPHICS.sfRenderWindow_setIcon(renderWindow, width, height, pixels)


Loader.GRAPHICS.sfRenderWindow_setVisible.restype = None
Loader.GRAPHICS.sfRenderWindow_setVisible.argtypes = [ctypes.POINTER(sfRenderWindow), ctypes.c_int]

def sfRenderWindow_setVisible(renderWindow, visible):	
	'''
	Args:
		renderWindow: ctypes.POINTER(sfRenderWindow)
		visible: ctypes.c_int
	Returns:
		None
	'''
	return Loader.GRAPHICS.sfRenderWindow_setVisible(renderWindow, visible)


Loader.GRAPHICS.sfRenderWindow_setVerticalSyncEnabled.restype = None
Loader.GRAPHICS.sfRenderWindow_setVerticalSyncEnabled.argtypes = [ctypes.POINTER(sfRenderWindow), ctypes.c_int]

def sfRenderWindow_setVerticalSyncEnabled(renderWindow, enabled):	
	'''
	Args:
		renderWindow: ctypes.POINTER(sfRenderWindow)
		enabled: ctypes.c_int
	Returns:
		None
	'''
	return Loader.GRAPHICS.sfRenderWindow_setVerticalSyncEnabled(renderWindow, enabled)


Loader.GRAPHICS.sfRenderWindow_setMouseCursorVisible.restype = None
Loader.GRAPHICS.sfRenderWindow_setMouseCursorVisible.argtypes = [ctypes.POINTER(sfRenderWindow), ctypes.c_int]

def sfRenderWindow_setMouseCursorVisible(renderWindow, show):	
	'''
	Args:
		renderWindow: ctypes.POINTER(sfRenderWindow)
		show: ctypes.c_int
	Returns:
		None
	'''
	return Loader.GRAPHICS.sfRenderWindow_setMouseCursorVisible(renderWindow, show)


Loader.GRAPHICS.sfRenderWindow_setMouseCursorGrabbed.restype = None
Loader.GRAPHICS.sfRenderWindow_setMouseCursorGrabbed.argtypes = [ctypes.POINTER(sfRenderWindow), ctypes.c_int]

def sfRenderWindow_setMouseCursorGrabbed(renderWindow, grabbed):	
	'''
	Args:
		renderWindow: ctypes.POINTER(sfRenderWindow)
		grabbed: ctypes.c_int
	Returns:
		None
	'''
	return Loader.GRAPHICS.sfRenderWindow_setMouseCursorGrabbed(renderWindow, grabbed)


Loader.GRAPHICS.sfRenderWindow_setMouseCursor.restype = None
Loader.GRAPHICS.sfRenderWindow_setMouseCursor.argtypes = [ctypes.POINTER(sfRenderWindow), ctypes.POINTER(sfCursor)]

def sfRenderWindow_setMouseCursor(window, cursor):	
	'''
	Args:
		window: ctypes.POINTER(sfRenderWindow)
		cursor: ctypes.POINTER(sfCursor)
	Returns:
		None
	'''
	return Loader.GRAPHICS.sfRenderWindow_setMouseCursor(window, cursor)


Loader.GRAPHICS.sfRenderWindow_setKeyRepeatEnabled.restype = None
Loader.GRAPHICS.sfRenderWindow_setKeyRepeatEnabled.argtypes = [ctypes.POINTER(sfRenderWindow), ctypes.c_int]

def sfRenderWindow_setKeyRepeatEnabled(renderWindow, enabled):	
	'''
	Args:
		renderWindow: ctypes.POINTER(sfRenderWindow)
		enabled: ctypes.c_int
	Returns:
		None
	'''
	return Loader.GRAPHICS.sfRenderWindow_setKeyRepeatEnabled(renderWindow, enabled)


Loader.GRAPHICS.sfRenderWindow_setFramerateLimit.restype = None
Loader.GRAPHICS.sfRenderWindow_setFramerateLimit.argtypes = [ctypes.POINTER(sfRenderWindow), ctypes.c_uint]

def sfRenderWindow_setFramerateLimit(renderWindow, limit):	
	'''
	Args:
		renderWindow: ctypes.POINTER(sfRenderWindow)
		limit: ctypes.c_uint
	Returns:
		None
	'''
	return Loader.GRAPHICS.sfRenderWindow_setFramerateLimit(renderWindow, limit)


Loader.GRAPHICS.sfRenderWindow_setJoystickThreshold.restype = None
Loader.GRAPHICS.sfRenderWindow_setJoystickThreshold.argtypes = [ctypes.POINTER(sfRenderWindow), ctypes.c_float]

def sfRenderWindow_setJoystickThreshold(renderWindow, threshold):	
	'''
	Args:
		renderWindow: ctypes.POINTER(sfRenderWindow)
		threshold: ctypes.c_float
	Returns:
		None
	'''
	return Loader.GRAPHICS.sfRenderWindow_setJoystickThreshold(renderWindow, threshold)


Loader.GRAPHICS.sfRenderWindow_setActive.restype = ctypes.c_int
Loader.GRAPHICS.sfRenderWindow_setActive.argtypes = [ctypes.POINTER(sfRenderWindow), ctypes.c_int]

def sfRenderWindow_setActive(renderWindow, active):	
	'''
	Args:
		renderWindow: ctypes.POINTER(sfRenderWindow)
		active: ctypes.c_int
	Returns:
		ctypes.c_int
	'''
	return Loader.GRAPHICS.sfRenderWindow_setActive(renderWindow, active)


Loader.GRAPHICS.sfRenderWindow_requestFocus.restype = None
Loader.GRAPHICS.sfRenderWindow_requestFocus.argtypes = [ctypes.POINTER(sfRenderWindow)]

def sfRenderWindow_requestFocus(renderWindow):	
	'''
	Args:
		renderWindow: ctypes.POINTER(sfRenderWindow)
	Returns:
		None
	'''
	return Loader.GRAPHICS.sfRenderWindow_requestFocus(renderWindow)


Loader.GRAPHICS.sfRenderWindow_hasFocus.restype = ctypes.c_int
Loader.GRAPHICS.sfRenderWindow_hasFocus.argtypes = [ctypes.POINTER(sfRenderWindow)]

def sfRenderWindow_hasFocus(renderWindow):	
	'''
	Args:
		renderWindow: ctypes.POINTER(sfRenderWindow)
	Returns:
		ctypes.c_int
	'''
	return Loader.GRAPHICS.sfRenderWindow_hasFocus(renderWindow)


Loader.GRAPHICS.sfRenderWindow_display.restype = None
Loader.GRAPHICS.sfRenderWindow_display.argtypes = [ctypes.POINTER(sfRenderWindow)]

def sfRenderWindow_display(renderWindow):	
	'''
	Args:
		renderWindow: ctypes.POINTER(sfRenderWindow)
	Returns:
		None
	'''
	return Loader.GRAPHICS.sfRenderWindow_display(renderWindow)


Loader.GRAPHICS.sfRenderWindow_getSystemHandle.restype = sfWindowHandle
Loader.GRAPHICS.sfRenderWindow_getSystemHandle.argtypes = [ctypes.POINTER(sfRenderWindow)]

def sfRenderWindow_getSystemHandle(renderWindow):	
	'''
	Args:
		renderWindow: ctypes.POINTER(sfRenderWindow)
	Returns:
		sfWindowHandle
	'''
	return Loader.GRAPHICS.sfRenderWindow_getSystemHandle(renderWindow)


Loader.GRAPHICS.sfRenderWindow_clear.restype = None
Loader.GRAPHICS.sfRenderWindow_clear.argtypes = [ctypes.POINTER(sfRenderWindow), sfColor]

def sfRenderWindow_clear(renderWindow, color):	
	'''
	Args:
		renderWindow: ctypes.POINTER(sfRenderWindow)
		color: sfColor
	Returns:
		None
	'''
	return Loader.GRAPHICS.sfRenderWindow_clear(renderWindow, color)


Loader.GRAPHICS.sfRenderWindow_setView.restype = None
Loader.GRAPHICS.sfRenderWindow_setView.argtypes = [ctypes.POINTER(sfRenderWindow), ctypes.POINTER(sfView)]

def sfRenderWindow_setView(renderWindow, view):	
	'''
	Args:
		renderWindow: ctypes.POINTER(sfRenderWindow)
		view: ctypes.POINTER(sfView)
	Returns:
		None
	'''
	return Loader.GRAPHICS.sfRenderWindow_setView(renderWindow, view)


Loader.GRAPHICS.sfRenderWindow_getView.restype = ctypes.POINTER(sfView)
Loader.GRAPHICS.sfRenderWindow_getView.argtypes = [ctypes.POINTER(sfRenderWindow)]

def sfRenderWindow_getView(renderWindow):	
	'''
	Args:
		renderWindow: ctypes.POINTER(sfRenderWindow)
	Returns:
		ctypes.POINTER(sfView)
	'''
	return Loader.GRAPHICS.sfRenderWindow_getView(renderWindow)


Loader.GRAPHICS.sfRenderWindow_getDefaultView.restype = ctypes.POINTER(sfView)
Loader.GRAPHICS.sfRenderWindow_getDefaultView.argtypes = [ctypes.POINTER(sfRenderWindow)]

def sfRenderWindow_getDefaultView(renderWindow):	
	'''
	Args:
		renderWindow: ctypes.POINTER(sfRenderWindow)
	Returns:
		ctypes.POINTER(sfView)
	'''
	return Loader.GRAPHICS.sfRenderWindow_getDefaultView(renderWindow)


Loader.GRAPHICS.sfRenderWindow_getViewport.restype = sfIntRect
Loader.GRAPHICS.sfRenderWindow_getViewport.argtypes = [ctypes.POINTER(sfRenderWindow), ctypes.POINTER(sfView)]

def sfRenderWindow_getViewport(renderWindow, view):	
	'''
	Args:
		renderWindow: ctypes.POINTER(sfRenderWindow)
		view: ctypes.POINTER(sfView)
	Returns:
		sfIntRect
	'''
	return Loader.GRAPHICS.sfRenderWindow_getViewport(renderWindow, view)


Loader.GRAPHICS.sfRenderWindow_mapPixelToCoords.restype = sfVector2f
Loader.GRAPHICS.sfRenderWindow_mapPixelToCoords.argtypes = [ctypes.POINTER(sfRenderWindow), sfVector2i, ctypes.POINTER(sfView)]

def sfRenderWindow_mapPixelToCoords(renderWindow, point, view):	
	'''
	Args:
		renderWindow: ctypes.POINTER(sfRenderWindow)
		point: sfVector2i
		view: ctypes.POINTER(sfView)
	Returns:
		sfVector2f
	'''
	return Loader.GRAPHICS.sfRenderWindow_mapPixelToCoords(renderWindow, point, view)


Loader.GRAPHICS.sfRenderWindow_mapCoordsToPixel.restype = sfVector2i
Loader.GRAPHICS.sfRenderWindow_mapCoordsToPixel.argtypes = [ctypes.POINTER(sfRenderWindow), sfVector2f, ctypes.POINTER(sfView)]

def sfRenderWindow_mapCoordsToPixel(renderWindow, point, view):	
	'''
	Args:
		renderWindow: ctypes.POINTER(sfRenderWindow)
		point: sfVector2f
		view: ctypes.POINTER(sfView)
	Returns:
		sfVector2i
	'''
	return Loader.GRAPHICS.sfRenderWindow_mapCoordsToPixel(renderWindow, point, view)


Loader.GRAPHICS.sfRenderWindow_drawSprite.restype = None
Loader.GRAPHICS.sfRenderWindow_drawSprite.argtypes = [ctypes.POINTER(sfRenderWindow), ctypes.POINTER(sfSprite), ctypes.POINTER(sfRenderStates)]

def sfRenderWindow_drawSprite(renderWindow, object, states):	
	'''
	Args:
		renderWindow: ctypes.POINTER(sfRenderWindow)
		object: ctypes.POINTER(sfSprite)
		states: ctypes.POINTER(sfRenderStates)
	Returns:
		None
	'''
	return Loader.GRAPHICS.sfRenderWindow_drawSprite(renderWindow, object, states)


Loader.GRAPHICS.sfRenderWindow_drawText.restype = None
Loader.GRAPHICS.sfRenderWindow_drawText.argtypes = [ctypes.POINTER(sfRenderWindow), ctypes.POINTER(sfText), ctypes.POINTER(sfRenderStates)]

def sfRenderWindow_drawText(renderWindow, object, states):	
	'''
	Args:
		renderWindow: ctypes.POINTER(sfRenderWindow)
		object: ctypes.POINTER(sfText)
		states: ctypes.POINTER(sfRenderStates)
	Returns:
		None
	'''
	return Loader.GRAPHICS.sfRenderWindow_drawText(renderWindow, object, states)


Loader.GRAPHICS.sfRenderWindow_drawShape.restype = None
Loader.GRAPHICS.sfRenderWindow_drawShape.argtypes = [ctypes.POINTER(sfRenderWindow), ctypes.POINTER(sfShape), ctypes.POINTER(sfRenderStates)]

def sfRenderWindow_drawShape(renderWindow, object, states):	
	'''
	Args:
		renderWindow: ctypes.POINTER(sfRenderWindow)
		object: ctypes.POINTER(sfShape)
		states: ctypes.POINTER(sfRenderStates)
	Returns:
		None
	'''
	return Loader.GRAPHICS.sfRenderWindow_drawShape(renderWindow, object, states)


Loader.GRAPHICS.sfRenderWindow_drawCircleShape.restype = None
Loader.GRAPHICS.sfRenderWindow_drawCircleShape.argtypes = [ctypes.POINTER(sfRenderWindow), ctypes.POINTER(sfCircleShape), ctypes.POINTER(sfRenderStates)]

def sfRenderWindow_drawCircleShape(renderWindow, object, states):	
	'''
	Args:
		renderWindow: ctypes.POINTER(sfRenderWindow)
		object: ctypes.POINTER(sfCircleShape)
		states: ctypes.POINTER(sfRenderStates)
	Returns:
		None
	'''
	return Loader.GRAPHICS.sfRenderWindow_drawCircleShape(renderWindow, object, states)


Loader.GRAPHICS.sfRenderWindow_drawConvexShape.restype = None
Loader.GRAPHICS.sfRenderWindow_drawConvexShape.argtypes = [ctypes.POINTER(sfRenderWindow), ctypes.POINTER(sfConvexShape), ctypes.POINTER(sfRenderStates)]

def sfRenderWindow_drawConvexShape(renderWindow, object, states):	
	'''
	Args:
		renderWindow: ctypes.POINTER(sfRenderWindow)
		object: ctypes.POINTER(sfConvexShape)
		states: ctypes.POINTER(sfRenderStates)
	Returns:
		None
	'''
	return Loader.GRAPHICS.sfRenderWindow_drawConvexShape(renderWindow, object, states)


Loader.GRAPHICS.sfRenderWindow_drawRectangleShape.restype = None
Loader.GRAPHICS.sfRenderWindow_drawRectangleShape.argtypes = [ctypes.POINTER(sfRenderWindow), ctypes.POINTER(sfRectangleShape), ctypes.POINTER(sfRenderStates)]

def sfRenderWindow_drawRectangleShape(renderWindow, object, states):	
	'''
	Args:
		renderWindow: ctypes.POINTER(sfRenderWindow)
		object: ctypes.POINTER(sfRectangleShape)
		states: ctypes.POINTER(sfRenderStates)
	Returns:
		None
	'''
	return Loader.GRAPHICS.sfRenderWindow_drawRectangleShape(renderWindow, object, states)


Loader.GRAPHICS.sfRenderWindow_drawVertexArray.restype = None
Loader.GRAPHICS.sfRenderWindow_drawVertexArray.argtypes = [ctypes.POINTER(sfRenderWindow), ctypes.POINTER(sfVertexArray), ctypes.POINTER(sfRenderStates)]

def sfRenderWindow_drawVertexArray(renderWindow, object, states):	
	'''
	Args:
		renderWindow: ctypes.POINTER(sfRenderWindow)
		object: ctypes.POINTER(sfVertexArray)
		states: ctypes.POINTER(sfRenderStates)
	Returns:
		None
	'''
	return Loader.GRAPHICS.sfRenderWindow_drawVertexArray(renderWindow, object, states)


Loader.GRAPHICS.sfRenderWindow_drawVertexBuffer.restype = None
Loader.GRAPHICS.sfRenderWindow_drawVertexBuffer.argtypes = [ctypes.POINTER(sfRenderWindow), ctypes.POINTER(sfVertexBuffer), ctypes.POINTER(sfRenderStates)]

def sfRenderWindow_drawVertexBuffer(renderWindow, object, states):	
	'''
	Args:
		renderWindow: ctypes.POINTER(sfRenderWindow)
		object: ctypes.POINTER(sfVertexBuffer)
		states: ctypes.POINTER(sfRenderStates)
	Returns:
		None
	'''
	return Loader.GRAPHICS.sfRenderWindow_drawVertexBuffer(renderWindow, object, states)


Loader.GRAPHICS.sfRenderWindow_drawVertexBufferRange.restype = None
Loader.GRAPHICS.sfRenderWindow_drawVertexBufferRange.argtypes = [ctypes.POINTER(sfRenderWindow), ctypes.POINTER(sfVertexBuffer), ctypes.c_ulonglong, ctypes.c_ulonglong, ctypes.POINTER(sfRenderStates)]

def sfRenderWindow_drawVertexBufferRange(renderWindow, object, firstVertex, vertexCount, states):	
	'''
	Args:
		renderWindow: ctypes.POINTER(sfRenderWindow)
		object: ctypes.POINTER(sfVertexBuffer)
		firstVertex: ctypes.c_ulonglong
		vertexCount: ctypes.c_ulonglong
		states: ctypes.POINTER(sfRenderStates)
	Returns:
		None
	'''
	return Loader.GRAPHICS.sfRenderWindow_drawVertexBufferRange(renderWindow, object, firstVertex, vertexCount, states)


Loader.GRAPHICS.sfRenderWindow_drawPrimitives.restype = None
Loader.GRAPHICS.sfRenderWindow_drawPrimitives.argtypes = [ctypes.POINTER(sfRenderWindow), ctypes.POINTER(sfVertex), ctypes.c_ulonglong, ctypes.c_int, ctypes.POINTER(sfRenderStates)]

def sfRenderWindow_drawPrimitives(renderWindow, vertices, vertexCount, type_, states):	
	'''
	Args:
		renderWindow: ctypes.POINTER(sfRenderWindow)
		vertices: ctypes.POINTER(sfVertex)
		vertexCount: ctypes.c_ulonglong
		type: ctypes.c_int
		states: ctypes.POINTER(sfRenderStates)
	Returns:
		None
	'''
	return Loader.GRAPHICS.sfRenderWindow_drawPrimitives(renderWindow, vertices, vertexCount, type_, states)


Loader.GRAPHICS.sfRenderWindow_pushGLStates.restype = None
Loader.GRAPHICS.sfRenderWindow_pushGLStates.argtypes = [ctypes.POINTER(sfRenderWindow)]

def sfRenderWindow_pushGLStates(renderWindow):	
	'''
	Args:
		renderWindow: ctypes.POINTER(sfRenderWindow)
	Returns:
		None
	'''
	return Loader.GRAPHICS.sfRenderWindow_pushGLStates(renderWindow)


Loader.GRAPHICS.sfRenderWindow_popGLStates.restype = None
Loader.GRAPHICS.sfRenderWindow_popGLStates.argtypes = [ctypes.POINTER(sfRenderWindow)]

def sfRenderWindow_popGLStates(renderWindow):	
	'''
	Args:
		renderWindow: ctypes.POINTER(sfRenderWindow)
	Returns:
		None
	'''
	return Loader.GRAPHICS.sfRenderWindow_popGLStates(renderWindow)


Loader.GRAPHICS.sfRenderWindow_resetGLStates.restype = None
Loader.GRAPHICS.sfRenderWindow_resetGLStates.argtypes = [ctypes.POINTER(sfRenderWindow)]

def sfRenderWindow_resetGLStates(renderWindow):	
	'''
	Args:
		renderWindow: ctypes.POINTER(sfRenderWindow)
	Returns:
		None
	'''
	return Loader.GRAPHICS.sfRenderWindow_resetGLStates(renderWindow)


Loader.GRAPHICS.sfMouse_getPositionRenderWindow.restype = sfVector2i
Loader.GRAPHICS.sfMouse_getPositionRenderWindow.argtypes = [ctypes.POINTER(sfRenderWindow)]

def sfMouse_getPositionRenderWindow(relativeTo):	
	'''
	Args:
		relativeTo: ctypes.POINTER(sfRenderWindow)
	Returns:
		sfVector2i
	'''
	return Loader.GRAPHICS.sfMouse_getPositionRenderWindow(relativeTo)


Loader.GRAPHICS.sfMouse_setPositionRenderWindow.restype = None
Loader.GRAPHICS.sfMouse_setPositionRenderWindow.argtypes = [sfVector2i, ctypes.POINTER(sfRenderWindow)]

def sfMouse_setPositionRenderWindow(position, relativeTo):	
	'''
	Args:
		position: sfVector2i
		relativeTo: ctypes.POINTER(sfRenderWindow)
	Returns:
		None
	'''
	return Loader.GRAPHICS.sfMouse_setPositionRenderWindow(position, relativeTo)


Loader.GRAPHICS.sfTouch_getPositionRenderWindow.restype = sfVector2i
Loader.GRAPHICS.sfTouch_getPositionRenderWindow.argtypes = [ctypes.c_uint, ctypes.POINTER(sfRenderWindow)]

def sfTouch_getPositionRenderWindow(finger, relativeTo):	
	'''
	Args:
		finger: ctypes.c_uint
		relativeTo: ctypes.POINTER(sfRenderWindow)
	Returns:
		sfVector2i
	'''
	return Loader.GRAPHICS.sfTouch_getPositionRenderWindow(finger, relativeTo)
