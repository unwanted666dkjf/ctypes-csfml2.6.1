import ctypes

from .types import (
	sfTexture,
	sfShader
)
from .transform import sfTransform
from .blendmode import sfBlendMode

from ..loader import Loader


class sfRenderStates(ctypes.Structure):
	_fields_ = [
		("blendMode", sfBlendMode),
		("transform", sfTransform),
		("texture", ctypes.POINTER(sfTexture)),
		("shader", ctypes.POINTER(sfShader))
	]


Loader.GRAPHICS.sfRenderStates_default.restype = sfRenderStates

def sfRenderStates_default():
	'''
	Args:
		void: None
	Returns:
		sfRenderStates
	'''
	return Loader.GRAPHICS.sfRenderStates_default()
