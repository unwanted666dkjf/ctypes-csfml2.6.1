import ctypes

from .types import (
	sfRectangleShape,
	sfRenderTexture,
	sfCircleShape,
	sfConvexShape,
	sfVertexBuffer,
	sfVertexArray,
	sfSprite,
	sfShape,
	sfText,
	sfView
)
from .color import sfColor
from .rect import sfIntRect
from .renderstates import sfRenderStates

from ..loader import Loader
from ..system.vector2 import (
	sfVector2f,
	sfVector2i,
	sfVector2u
)
from ..window.window import sfContextSettings


Loader.GRAPHICS.sfRenderTexture_create.restype = ctypes.POINTER(sfRenderTexture)
Loader.GRAPHICS.sfRenderTexture_create.argtypes = [ctypes.c_uint, ctypes.c_uint, ctypes.c_int]

def sfRenderTexture_create(width, height, depthBuffer):	
	'''
	Args:
		width: ctypes.c_uint
		height: ctypes.c_uint
		depthBuffer: ctypes.c_int
	Returns:
		ctypes.POINTER(sfRenderTexture)
	'''
	return Loader.GRAPHICS.sfRenderTexture_create(width, height, depthBuffer)


Loader.GRAPHICS.sfRenderTexture_createWithSettings.restype = ctypes.POINTER(sfRenderTexture)
Loader.GRAPHICS.sfRenderTexture_createWithSettings.argtypes = [ctypes.c_uint, ctypes.c_uint, ctypes.POINTER(sfContextSettings)]

def sfRenderTexture_createWithSettings(width, height, settings):	
	'''
	Args:
		width: ctypes.c_uint
		height: ctypes.c_uint
		settings: ctypes.POINTER(sfContextSettings)
	Returns:
		ctypes.POINTER(sfRenderTexture)
	'''
	return Loader.GRAPHICS.sfRenderTexture_createWithSettings(width, height, settings)


Loader.GRAPHICS.sfRenderTexture_destroy.restype = None
Loader.GRAPHICS.sfRenderTexture_destroy.argtypes = [ctypes.POINTER(sfRenderTexture)]

def sfRenderTexture_destroy(renderTexture):	
	'''
	Args:
		renderTexture: ctypes.POINTER(sfRenderTexture)
	Returns:
		None
	'''
	return Loader.GRAPHICS.sfRenderTexture_destroy(renderTexture)


Loader.GRAPHICS.sfRenderTexture_getSize.restype = sfVector2u
Loader.GRAPHICS.sfRenderTexture_getSize.argtypes = [ctypes.POINTER(sfRenderTexture)]

def sfRenderTexture_getSize(renderTexture):	
	'''
	Args:
		renderTexture: ctypes.POINTER(sfRenderTexture)
	Returns:
		sfVector2u
	'''
	return Loader.GRAPHICS.sfRenderTexture_getSize(renderTexture)


Loader.GRAPHICS.sfRenderTexture_isSrgb.restype = ctypes.c_int
Loader.GRAPHICS.sfRenderTexture_isSrgb.argtypes = [ctypes.POINTER(sfRenderTexture)]

def sfRenderTexture_isSrgb(renderTexture):	
	'''
	Args:
		renderTexture: ctypes.POINTER(sfRenderTexture)
	Returns:
		ctypes.c_int
	'''
	return Loader.GRAPHICS.sfRenderTexture_isSrgb(renderTexture)


Loader.GRAPHICS.sfRenderTexture_setActive.restype = ctypes.c_int
Loader.GRAPHICS.sfRenderTexture_setActive.argtypes = [ctypes.POINTER(sfRenderTexture), ctypes.c_int]

def sfRenderTexture_setActive(renderTexture, active):	
	'''
	Args:
		renderTexture: ctypes.POINTER(sfRenderTexture)
		active: ctypes.c_int
	Returns:
		ctypes.c_int
	'''
	return Loader.GRAPHICS.sfRenderTexture_setActive(renderTexture, active)


Loader.GRAPHICS.sfRenderTexture_display.restype = None
Loader.GRAPHICS.sfRenderTexture_display.argtypes = [ctypes.POINTER(sfRenderTexture)]

def sfRenderTexture_display(renderTexture):	
	'''
	Args:
		renderTexture: ctypes.POINTER(sfRenderTexture)
	Returns:
		None
	'''
	return Loader.GRAPHICS.sfRenderTexture_display(renderTexture)


Loader.GRAPHICS.sfRenderTexture_clear.restype = None
Loader.GRAPHICS.sfRenderTexture_clear.argtypes = [ctypes.POINTER(sfRenderTexture), sfColor]

def sfRenderTexture_clear(renderTexture, color):	
	'''
	Args:
		renderTexture: ctypes.POINTER(sfRenderTexture)
		color: sfColor
	Returns:
		None
	'''
	return Loader.GRAPHICS.sfRenderTexture_clear(renderTexture, color)


Loader.GRAPHICS.sfRenderTexture_setView.restype = None
Loader.GRAPHICS.sfRenderTexture_setView.argtypes = [ctypes.POINTER(sfRenderTexture), ctypes.POINTER(sfView)]

def sfRenderTexture_setView(renderTexture, view):	
	'''
	Args:
		renderTexture: ctypes.POINTER(sfRenderTexture)
		view: ctypes.POINTER(sfView)
	Returns:
		None
	'''
	return Loader.GRAPHICS.sfRenderTexture_setView(renderTexture, view)


Loader.GRAPHICS.sfRenderTexture_getView.restype = ctypes.POINTER(sfView)
Loader.GRAPHICS.sfRenderTexture_getView.argtypes = [ctypes.POINTER(sfRenderTexture)]

def sfRenderTexture_getView(renderTexture):	
	'''
	Args:
		renderTexture: ctypes.POINTER(sfRenderTexture)
	Returns:
		ctypes.POINTER(sfView)
	'''
	return Loader.GRAPHICS.sfRenderTexture_getView(renderTexture)


Loader.GRAPHICS.sfRenderTexture_getDefaultView.restype = ctypes.POINTER(sfView)
Loader.GRAPHICS.sfRenderTexture_getDefaultView.argtypes = [ctypes.POINTER(sfRenderTexture)]

def sfRenderTexture_getDefaultView(renderTexture):	
	'''
	Args:
		renderTexture: ctypes.POINTER(sfRenderTexture)
	Returns:
		ctypes.POINTER(sfView)
	'''
	return Loader.GRAPHICS.sfRenderTexture_getDefaultView(renderTexture)


Loader.GRAPHICS.sfRenderTexture_getViewport.restype = sfIntRect
Loader.GRAPHICS.sfRenderTexture_getViewport.argtypes = [ctypes.POINTER(sfRenderTexture), ctypes.POINTER(sfView)]

def sfRenderTexture_getViewport(renderTexture, view):	
	'''
	Args:
		renderTexture: ctypes.POINTER(sfRenderTexture)
		view: ctypes.POINTER(sfView)
	Returns:
		sfIntRect
	'''
	return Loader.GRAPHICS.sfRenderTexture_getViewport(renderTexture, view)


Loader.GRAPHICS.sfRenderTexture_mapPixelToCoords.restype = sfVector2f
Loader.GRAPHICS.sfRenderTexture_mapPixelToCoords.argtypes = [ctypes.POINTER(sfRenderTexture), sfVector2i, ctypes.POINTER(sfView)]

def sfRenderTexture_mapPixelToCoords(renderTexture, point, view):	
	'''
	Args:
		renderTexture: ctypes.POINTER(sfRenderTexture)
		point: sfVector2i
		view: ctypes.POINTER(sfView)
	Returns:
		sfVector2f
	'''
	return Loader.GRAPHICS.sfRenderTexture_mapPixelToCoords(renderTexture, point, view)


Loader.GRAPHICS.sfRenderTexture_mapCoordsToPixel.restype = sfVector2i
Loader.GRAPHICS.sfRenderTexture_mapCoordsToPixel.argtypes = [ctypes.POINTER(sfRenderTexture), sfVector2f, ctypes.POINTER(sfView)]

def sfRenderTexture_mapCoordsToPixel(renderTexture, point, view):	
	'''
	Args:
		renderTexture: ctypes.POINTER(sfRenderTexture)
		point: sfVector2f
		view: ctypes.POINTER(sfView)
	Returns:
		sfVector2i
	'''
	return Loader.GRAPHICS.sfRenderTexture_mapCoordsToPixel(renderTexture, point, view)


Loader.GRAPHICS.sfRenderTexture_drawSprite.restype = None
Loader.GRAPHICS.sfRenderTexture_drawSprite.argtypes = [ctypes.POINTER(sfRenderTexture), ctypes.POINTER(sfSprite), ctypes.POINTER(sfRenderStates)]

def sfRenderTexture_drawSprite(renderTexture, object, states):	
	'''
	Args:
		renderTexture: ctypes.POINTER(sfRenderTexture)
		object: ctypes.POINTER(sfSprite)
		states: ctypes.POINTER(sfRenderStates)
	Returns:
		None
	'''
	return Loader.GRAPHICS.sfRenderTexture_drawSprite(renderTexture, object, states)


Loader.GRAPHICS.sfRenderTexture_drawText.restype = None
Loader.GRAPHICS.sfRenderTexture_drawText.argtypes = [ctypes.POINTER(sfRenderTexture), ctypes.POINTER(sfText), ctypes.POINTER(sfRenderStates)]

def sfRenderTexture_drawText(renderTexture, object, states):	
	'''
	Args:
		renderTexture: ctypes.POINTER(sfRenderTexture)
		object: ctypes.POINTER(sfText)
		states: ctypes.POINTER(sfRenderStates)
	Returns:
		None
	'''
	return Loader.GRAPHICS.sfRenderTexture_drawText(renderTexture, object, states)


Loader.GRAPHICS.sfRenderTexture_drawShape.restype = None
Loader.GRAPHICS.sfRenderTexture_drawShape.argtypes = [ctypes.POINTER(sfRenderTexture), ctypes.POINTER(sfShape), ctypes.POINTER(sfRenderStates)]

def sfRenderTexture_drawShape(renderTexture, object, states):	
	'''
	Args:
		renderTexture: ctypes.POINTER(sfRenderTexture)
		object: ctypes.POINTER(sfShape)
		states: ctypes.POINTER(sfRenderStates)
	Returns:
		None
	'''
	return Loader.GRAPHICS.sfRenderTexture_drawShape(renderTexture, object, states)


Loader.GRAPHICS.sfRenderTexture_drawCircleShape.restype = None
Loader.GRAPHICS.sfRenderTexture_drawCircleShape.argtypes = [ctypes.POINTER(sfRenderTexture), ctypes.POINTER(sfCircleShape), ctypes.POINTER(sfRenderStates)]

def sfRenderTexture_drawCircleShape(renderTexture, object, states):	
	'''
	Args:
		renderTexture: ctypes.POINTER(sfRenderTexture)
		object: ctypes.POINTER(sfCircleShape)
		states: ctypes.POINTER(sfRenderStates)
	Returns:
		None
	'''
	return Loader.GRAPHICS.sfRenderTexture_drawCircleShape(renderTexture, object, states)


Loader.GRAPHICS.sfRenderTexture_drawConvexShape.restype = None
Loader.GRAPHICS.sfRenderTexture_drawConvexShape.argtypes = [ctypes.POINTER(sfRenderTexture), ctypes.POINTER(sfConvexShape), ctypes.POINTER(sfRenderStates)]

def sfRenderTexture_drawConvexShape(renderTexture, object, states):	
	'''
	Args:
		renderTexture: ctypes.POINTER(sfRenderTexture)
		object: ctypes.POINTER(sfConvexShape)
		states: ctypes.POINTER(sfRenderStates)
	Returns:
		None
	'''
	return Loader.GRAPHICS.sfRenderTexture_drawConvexShape(renderTexture, object, states)


Loader.GRAPHICS.sfRenderTexture_drawRectangleShape.restype = None
Loader.GRAPHICS.sfRenderTexture_drawRectangleShape.argtypes = [ctypes.POINTER(sfRenderTexture), ctypes.POINTER(sfRectangleShape), ctypes.POINTER(sfRenderStates)]

def sfRenderTexture_drawRectangleShape(renderTexture, object, states):	
	'''
	Args:
		renderTexture: ctypes.POINTER(sfRenderTexture)
		object: ctypes.POINTER(sfRectangleShape)
		states: ctypes.POINTER(sfRenderStates)
	Returns:
		None
	'''
	return Loader.GRAPHICS.sfRenderTexture_drawRectangleShape(renderTexture, object, states)


Loader.GRAPHICS.sfRenderTexture_drawVertexArray.restype = None
Loader.GRAPHICS.sfRenderTexture_drawVertexArray.argtypes = [ctypes.POINTER(sfRenderTexture), ctypes.POINTER(sfVertexArray), ctypes.POINTER(sfRenderStates)]

def sfRenderTexture_drawVertexArray(renderTexture, object, states):	
	'''
	Args:
		renderTexture: ctypes.POINTER(sfRenderTexture)
		object: ctypes.POINTER(sfVertexArray)
		states: ctypes.POINTER(sfRenderStates)
	Returns:
		None
	'''
	return Loader.GRAPHICS.sfRenderTexture_drawVertexArray(renderTexture, object, states)


Loader.GRAPHICS.sfRenderTexture_drawVertexBuffer.restype = None
Loader.GRAPHICS.sfRenderTexture_drawVertexBuffer.argtypes = [ctypes.POINTER(sfRenderTexture), ctypes.POINTER(sfVertexBuffer), ctypes.POINTER(sfRenderStates)]

def sfRenderTexture_drawVertexBuffer(renderTexture, object, states):	
	'''
	Args:
		renderTexture: ctypes.POINTER(sfRenderTexture)
		object: ctypes.POINTER(sfVertexBuffer)
		states: ctypes.POINTER(sfRenderStates)
	Returns:
		None
	'''
	return Loader.GRAPHICS.sfRenderTexture_drawVertexBuffer(renderTexture, object, states)


Loader.GRAPHICS.sfRenderTexture_drawVertexBufferRange.restype = None
Loader.GRAPHICS.sfRenderTexture_drawVertexBufferRange.argtypes = [ctypes.POINTER(sfRenderTexture), ctypes.POINTER(sfVertexBuffer), ctypes.c_ulonglong, ctypes.c_ulonglong, ctypes.POINTER(sfRenderStates)]

def sfRenderTexture_drawVertexBufferRange(renderTexture, object, firstVertex, vertexCount, states):	
	'''
	Args:
		renderTexture: ctypes.POINTER(sfRenderTexture)
		object: ctypes.POINTER(sfVertexBuffer)
		firstVertex: ctypes.c_ulonglong
		vertexCount: ctypes.c_ulonglong
		states: ctypes.POINTER(sfRenderStates)
	Returns:
		None
	'''
	return Loader.GRAPHICS.sfRenderTexture_drawVertexBufferRange(renderTexture, object, firstVertex, vertexCount, states)


Loader.GRAPHICS.sfRenderTexture_drawPrimitives.restype = None
Loader.GRAPHICS.sfRenderTexture_drawPrimitives.argtypes = [ctypes.POINTER(sfRenderTexture), ctypes.POINTER(sfVertex), ctypes.c_ulonglong, ctypes.c_int, ctypes.POINTER(sfRenderStates)]

def sfRenderTexture_drawPrimitives(renderTexture, vertices, vertexCount, type_, states):	
	'''
	Args:
		renderTexture: ctypes.POINTER(sfRenderTexture)
		vertices: ctypes.POINTER(sfVertex)
		vertexCount: ctypes.c_ulonglong
		type: ctypes.c_int
		states: ctypes.POINTER(sfRenderStates)
	Returns:
		None
	'''
	return Loader.GRAPHICS.sfRenderTexture_drawPrimitives(renderTexture, vertices, vertexCount, type_, states)


Loader.GRAPHICS.sfRenderTexture_pushGLStates.restype = None
Loader.GRAPHICS.sfRenderTexture_pushGLStates.argtypes = [ctypes.POINTER(sfRenderTexture)]

def sfRenderTexture_pushGLStates(renderTexture):	
	'''
	Args:
		renderTexture: ctypes.POINTER(sfRenderTexture)
	Returns:
		None
	'''
	return Loader.GRAPHICS.sfRenderTexture_pushGLStates(renderTexture)


Loader.GRAPHICS.sfRenderTexture_popGLStates.restype = None
Loader.GRAPHICS.sfRenderTexture_popGLStates.argtypes = [ctypes.POINTER(sfRenderTexture)]

def sfRenderTexture_popGLStates(renderTexture):	
	'''
	Args:
		renderTexture: ctypes.POINTER(sfRenderTexture)
	Returns:
		None
	'''
	return Loader.GRAPHICS.sfRenderTexture_popGLStates(renderTexture)


Loader.GRAPHICS.sfRenderTexture_resetGLStates.restype = None
Loader.GRAPHICS.sfRenderTexture_resetGLStates.argtypes = [ctypes.POINTER(sfRenderTexture)]

def sfRenderTexture_resetGLStates(renderTexture):	
	'''
	Args:
		renderTexture: ctypes.POINTER(sfRenderTexture)
	Returns:
		None
	'''
	return Loader.GRAPHICS.sfRenderTexture_resetGLStates(renderTexture)


Loader.GRAPHICS.sfRenderTexture_getTexture.restype = ctypes.POINTER(sfTexture)
Loader.GRAPHICS.sfRenderTexture_getTexture.argtypes = [ctypes.POINTER(sfRenderTexture)]

def sfRenderTexture_getTexture(renderTexture):	
	'''
	Args:
		renderTexture: ctypes.POINTER(sfRenderTexture)
	Returns:
		ctypes.POINTER(sfTexture)
	'''
	return Loader.GRAPHICS.sfRenderTexture_getTexture(renderTexture)


Loader.GRAPHICS.sfRenderTexture_getMaximumAntialiasingLevel.restype = ctypes.c_uint

def sfRenderTexture_getMaximumAntialiasingLevel():	
	'''
	Args:
		void: None
	Returns:
		ctypes.c_uint
	'''
	return Loader.GRAPHICS.sfRenderTexture_getMaximumAntialiasingLevel()


Loader.GRAPHICS.sfRenderTexture_setSmooth.restype = None
Loader.GRAPHICS.sfRenderTexture_setSmooth.argtypes = [ctypes.POINTER(sfRenderTexture), ctypes.c_int]

def sfRenderTexture_setSmooth(renderTexture, smooth):	
	'''
	Args:
		renderTexture: ctypes.POINTER(sfRenderTexture)
		smooth: ctypes.c_int
	Returns:
		None
	'''
	return Loader.GRAPHICS.sfRenderTexture_setSmooth(renderTexture, smooth)


Loader.GRAPHICS.sfRenderTexture_isSmooth.restype = ctypes.c_int
Loader.GRAPHICS.sfRenderTexture_isSmooth.argtypes = [ctypes.POINTER(sfRenderTexture)]

def sfRenderTexture_isSmooth(renderTexture):	
	'''
	Args:
		renderTexture: ctypes.POINTER(sfRenderTexture)
	Returns:
		ctypes.c_int
	'''
	return Loader.GRAPHICS.sfRenderTexture_isSmooth(renderTexture)


Loader.GRAPHICS.sfRenderTexture_setRepeated.restype = None
Loader.GRAPHICS.sfRenderTexture_setRepeated.argtypes = [ctypes.POINTER(sfRenderTexture), ctypes.c_int]

def sfRenderTexture_setRepeated(renderTexture, repeated):	
	'''
	Args:
		renderTexture: ctypes.POINTER(sfRenderTexture)
		repeated: ctypes.c_int
	Returns:
		None
	'''
	return Loader.GRAPHICS.sfRenderTexture_setRepeated(renderTexture, repeated)


Loader.GRAPHICS.sfRenderTexture_isRepeated.restype = ctypes.c_int
Loader.GRAPHICS.sfRenderTexture_isRepeated.argtypes = [ctypes.POINTER(sfRenderTexture)]

def sfRenderTexture_isRepeated(renderTexture):	
	'''
	Args:
		renderTexture: ctypes.POINTER(sfRenderTexture)
	Returns:
		ctypes.c_int
	'''
	return Loader.GRAPHICS.sfRenderTexture_isRepeated(renderTexture)


Loader.GRAPHICS.sfRenderTexture_generateMipmap.restype = ctypes.c_int
Loader.GRAPHICS.sfRenderTexture_generateMipmap.argtypes = [ctypes.POINTER(sfRenderTexture)]

def sfRenderTexture_generateMipmap(renderTexture):	
	'''
	Args:
		renderTexture: ctypes.POINTER(sfRenderTexture)
	Returns:
		ctypes.c_int
	'''
	return Loader.GRAPHICS.sfRenderTexture_generateMipmap(renderTexture)

