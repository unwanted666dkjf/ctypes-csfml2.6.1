import ctypes

from .color import sfColor

from ..system.vector2 import sfVector2f


class sfVertex(ctypes.Structure):
	_fields_ = [
		("position", sfVector2f),
		("color", sfColor),
		("texCoords", sfVector2f)
	]
