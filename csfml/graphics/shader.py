import ctypes

from .types import (
	sfShader, 
	sfTexture
)
from .color import sfColor
from .glsl import (
	sfGlslVec2,
	sfGlslVec3,
	sfGlslVec4,
	sfGlslIVec2,
	sfGlslIVec3,
	sfGlslIVec4,
	sfGlslBVec2,
	sfGlslBVec3,
	sfGlslBVec4,
	sfGlslMat3,
	sfGlslMat4
)

from ..loader import Loader


Loader.GRAPHICS.sfShader_createFromFile.restype = ctypes.POINTER(sfShader)
Loader.GRAPHICS.sfShader_createFromFile.argtypes = [ctypes.c_char_p, ctypes.c_char_p, ctypes.c_char_p]

def sfShader_createFromFile(vertexShaderFilename, geometryShaderFilename, fragmentShaderFilename):	
	'''
	Args:
		vertexShaderFilename: ctypes.c_char_p
		geometryShaderFilename: ctypes.c_char_p
		fragmentShaderFilename: ctypes.c_char_p
	Returns:
		ctypes.POINTER(sfShader)
	'''
	return Loader.GRAPHICS.sfShader_createFromFile(vertexShaderFilename, geometryShaderFilename, fragmentShaderFilename)


Loader.GRAPHICS.sfShader_createFromMemory.restype = ctypes.POINTER(sfShader)
Loader.GRAPHICS.sfShader_createFromMemory.argtypes = [ctypes.c_char_p, ctypes.c_char_p, ctypes.c_char_p]

def sfShader_createFromMemory(vertexShader, geometryShader, fragmentShader):	
	'''
	Args:
		vertexShader: ctypes.c_char_p
		geometryShader: ctypes.c_char_p
		fragmentShader: ctypes.c_char_p
	Returns:
		ctypes.POINTER(sfShader)
	'''
	return Loader.GRAPHICS.sfShader_createFromMemory(vertexShader, geometryShader, fragmentShader)


Loader.GRAPHICS.sfShader_destroy.restype = None
Loader.GRAPHICS.sfShader_destroy.argtypes = [ctypes.POINTER(sfShader)]

def sfShader_destroy(shader):	
	'''
	Args:
		shader: ctypes.POINTER(sfShader)
	Returns:
		None
	'''
	return Loader.GRAPHICS.sfShader_destroy(shader)


Loader.GRAPHICS.sfShader_setFloatUniform.restype = None
Loader.GRAPHICS.sfShader_setFloatUniform.argtypes = [ctypes.POINTER(sfShader), ctypes.c_char_p, ctypes.c_float]

def sfShader_setFloatUniform(shader, name, x):	
	'''
	Args:
		shader: ctypes.POINTER(sfShader)
		name: ctypes.c_char_p
		x: ctypes.c_float
	Returns:
		None
	'''
	return Loader.GRAPHICS.sfShader_setFloatUniform(shader, name, x)


Loader.GRAPHICS.sfShader_setVec2Uniform.restype = None
Loader.GRAPHICS.sfShader_setVec2Uniform.argtypes = [ctypes.POINTER(sfShader), ctypes.c_char_p, sfGlslVec2]

def sfShader_setVec2Uniform(shader, name, vector):	
	'''
	Args:
		shader: ctypes.POINTER(sfShader)
		name: ctypes.c_char_p
		vector: sfGlslVec2
	Returns:
		None
	'''
	return Loader.GRAPHICS.sfShader_setVec2Uniform(shader, name, vector)


Loader.GRAPHICS.sfShader_setVec3Uniform.restype = None
Loader.GRAPHICS.sfShader_setVec3Uniform.argtypes = [ctypes.POINTER(sfShader), ctypes.c_char_p, sfGlslVec3]

def sfShader_setVec3Uniform(shader, name, vector):	
	'''
	Args:
		shader: ctypes.POINTER(sfShader)
		name: ctypes.c_char_p
		vector: sfGlslVec3
	Returns:
		None
	'''
	return Loader.GRAPHICS.sfShader_setVec3Uniform(shader, name, vector)


Loader.GRAPHICS.sfShader_setVec4Uniform.restype = None
Loader.GRAPHICS.sfShader_setVec4Uniform.argtypes = [ctypes.POINTER(sfShader), ctypes.c_char_p, sfGlslVec4]

def sfShader_setVec4Uniform(shader, name, vector):	
	'''
	Args:
		shader: ctypes.POINTER(sfShader)
		name: ctypes.c_char_p
		vector: sfGlslVec4
	Returns:
		None
	'''
	return Loader.GRAPHICS.sfShader_setVec4Uniform(shader, name, vector)


Loader.GRAPHICS.sfShader_setColorUniform.restype = None
Loader.GRAPHICS.sfShader_setColorUniform.argtypes = [ctypes.POINTER(sfShader), ctypes.c_char_p, sfColor]

def sfShader_setColorUniform(shader, name, color):	
	'''
	Args:
		shader: ctypes.POINTER(sfShader)
		name: ctypes.c_char_p
		color: sfColor
	Returns:
		None
	'''
	return Loader.GRAPHICS.sfShader_setColorUniform(shader, name, color)


Loader.GRAPHICS.sfShader_setIntUniform.restype = None
Loader.GRAPHICS.sfShader_setIntUniform.argtypes = [ctypes.POINTER(sfShader), ctypes.c_char_p, ctypes.c_int]

def sfShader_setIntUniform(shader, name, x):	
	'''
	Args:
		shader: ctypes.POINTER(sfShader)
		name: ctypes.c_char_p
		x: ctypes.c_int
	Returns:
		None
	'''
	return Loader.GRAPHICS.sfShader_setIntUniform(shader, name, x)


Loader.GRAPHICS.sfShader_setIvec2Uniform.restype = None
Loader.GRAPHICS.sfShader_setIvec2Uniform.argtypes = [ctypes.POINTER(sfShader), ctypes.c_char_p, sfGlslIvec2]

def sfShader_setIvec2Uniform(shader, name, vector):	
	'''
	Args:
		shader: ctypes.POINTER(sfShader)
		name: ctypes.c_char_p
		vector: sfGlslIvec2
	Returns:
		None
	'''
	return Loader.GRAPHICS.sfShader_setIvec2Uniform(shader, name, vector)


Loader.GRAPHICS.sfShader_setIvec3Uniform.restype = None
Loader.GRAPHICS.sfShader_setIvec3Uniform.argtypes = [ctypes.POINTER(sfShader), ctypes.c_char_p, sfGlslIvec3]

def sfShader_setIvec3Uniform(shader, name, vector):	
	'''
	Args:
		shader: ctypes.POINTER(sfShader)
		name: ctypes.c_char_p
		vector: sfGlslIvec3
	Returns:
		None
	'''
	return Loader.GRAPHICS.sfShader_setIvec3Uniform(shader, name, vector)


Loader.GRAPHICS.sfShader_setIvec4Uniform.restype = None
Loader.GRAPHICS.sfShader_setIvec4Uniform.argtypes = [ctypes.POINTER(sfShader), ctypes.c_char_p, sfGlslIvec4]

def sfShader_setIvec4Uniform(shader, name, vector):	
	'''
	Args:
		shader: ctypes.POINTER(sfShader)
		name: ctypes.c_char_p
		vector: sfGlslIvec4
	Returns:
		None
	'''
	return Loader.GRAPHICS.sfShader_setIvec4Uniform(shader, name, vector)


Loader.GRAPHICS.sfShader_setIntColorUniform.restype = None
Loader.GRAPHICS.sfShader_setIntColorUniform.argtypes = [ctypes.POINTER(sfShader), ctypes.c_char_p, sfColor]

def sfShader_setIntColorUniform(shader, name, color):	
	'''
	Args:
		shader: ctypes.POINTER(sfShader)
		name: ctypes.c_char_p
		color: sfColor
	Returns:
		None
	'''
	return Loader.GRAPHICS.sfShader_setIntColorUniform(shader, name, color)


Loader.GRAPHICS.sfShader_setBoolUniform.restype = None
Loader.GRAPHICS.sfShader_setBoolUniform.argtypes = [ctypes.POINTER(sfShader), ctypes.c_char_p, ctypes.c_int]

def sfShader_setBoolUniform(shader, name, x):	
	'''
	Args:
		shader: ctypes.POINTER(sfShader)
		name: ctypes.c_char_p
		x: ctypes.c_int
	Returns:
		None
	'''
	return Loader.GRAPHICS.sfShader_setBoolUniform(shader, name, x)


Loader.GRAPHICS.sfShader_setBvec2Uniform.restype = None
Loader.GRAPHICS.sfShader_setBvec2Uniform.argtypes = [ctypes.POINTER(sfShader), ctypes.c_char_p, sfGlslBvec2]

def sfShader_setBvec2Uniform(shader, name, vector):	
	'''
	Args:
		shader: ctypes.POINTER(sfShader)
		name: ctypes.c_char_p
		vector: sfGlslBvec2
	Returns:
		None
	'''
	return Loader.GRAPHICS.sfShader_setBvec2Uniform(shader, name, vector)


Loader.GRAPHICS.sfShader_setBvec3Uniform.restype = None
Loader.GRAPHICS.sfShader_setBvec3Uniform.argtypes = [ctypes.POINTER(sfShader), ctypes.c_char_p, sfGlslBvec3]

def sfShader_setBvec3Uniform(shader, name, vector):	
	'''
	Args:
		shader: ctypes.POINTER(sfShader)
		name: ctypes.c_char_p
		vector: sfGlslBvec3
	Returns:
		None
	'''
	return Loader.GRAPHICS.sfShader_setBvec3Uniform(shader, name, vector)


Loader.GRAPHICS.sfShader_setBvec4Uniform.restype = None
Loader.GRAPHICS.sfShader_setBvec4Uniform.argtypes = [ctypes.POINTER(sfShader), ctypes.c_char_p, sfGlslBvec4]

def sfShader_setBvec4Uniform(shader, name, vector):	
	'''
	Args:
		shader: ctypes.POINTER(sfShader)
		name: ctypes.c_char_p
		vector: sfGlslBvec4
	Returns:
		None
	'''
	return Loader.GRAPHICS.sfShader_setBvec4Uniform(shader, name, vector)


Loader.GRAPHICS.sfShader_setMat3Uniform.restype = None
Loader.GRAPHICS.sfShader_setMat3Uniform.argtypes = [ctypes.POINTER(sfShader), ctypes.c_char_p, ctypes.POINTER(sfGlslMat3)]

def sfShader_setMat3Uniform(shader, name, matrix):	
	'''
	Args:
		shader: ctypes.POINTER(sfShader)
		name: ctypes.c_char_p
		matrix: ctypes.POINTER(sfGlslMat3)
	Returns:
		None
	'''
	return Loader.GRAPHICS.sfShader_setMat3Uniform(shader, name, matrix)


Loader.GRAPHICS.sfShader_setMat4Uniform.restype = None
Loader.GRAPHICS.sfShader_setMat4Uniform.argtypes = [ctypes.POINTER(sfShader), ctypes.c_char_p, ctypes.POINTER(sfGlslMat4)]

def sfShader_setMat4Uniform(shader, name, matrix):	
	'''
	Args:
		shader: ctypes.POINTER(sfShader)
		name: ctypes.c_char_p
		matrix: ctypes.POINTER(sfGlslMat4)
	Returns:
		None
	'''
	return Loader.GRAPHICS.sfShader_setMat4Uniform(shader, name, matrix)


Loader.GRAPHICS.sfShader_setTextureUniform.restype = None
Loader.GRAPHICS.sfShader_setTextureUniform.argtypes = [ctypes.POINTER(sfShader), ctypes.c_char_p, ctypes.POINTER(sfTexture)]

def sfShader_setTextureUniform(shader, name, texture):	
	'''
	Args:
		shader: ctypes.POINTER(sfShader)
		name: ctypes.c_char_p
		texture: ctypes.POINTER(sfTexture)
	Returns:
		None
	'''
	return Loader.GRAPHICS.sfShader_setTextureUniform(shader, name, texture)


Loader.GRAPHICS.sfShader_setCurrentTextureUniform.restype = None
Loader.GRAPHICS.sfShader_setCurrentTextureUniform.argtypes = [ctypes.POINTER(sfShader), ctypes.c_char_p]

def sfShader_setCurrentTextureUniform(shader, name):	
	'''
	Args:
		shader: ctypes.POINTER(sfShader)
		name: ctypes.c_char_p
	Returns:
		None
	'''
	return Loader.GRAPHICS.sfShader_setCurrentTextureUniform(shader, name)


Loader.GRAPHICS.sfShader_setFloatUniformArray.restype = None
Loader.GRAPHICS.sfShader_setFloatUniformArray.argtypes = [ctypes.POINTER(sfShader), ctypes.c_char_p, ctypes.POINTER(ctypes.c_float), ctypes.c_ulonglong]

def sfShader_setFloatUniformArray(shader, name, scalarArray, length):	
	'''
	Args:
		shader: ctypes.POINTER(sfShader)
		name: ctypes.c_char_p
		scalarArray: ctypes.POINTER(ctypes.c_float)
		length: ctypes.c_ulonglong
	Returns:
		None
	'''
	return Loader.GRAPHICS.sfShader_setFloatUniformArray(shader, name, scalarArray, length)


Loader.GRAPHICS.sfShader_setVec2UniformArray.restype = None
Loader.GRAPHICS.sfShader_setVec2UniformArray.argtypes = [ctypes.POINTER(sfShader), ctypes.c_char_p, ctypes.POINTER(sfGlslVec2), ctypes.c_ulonglong]

def sfShader_setVec2UniformArray(shader, name, vectorArray, length):	
	'''
	Args:
		shader: ctypes.POINTER(sfShader)
		name: ctypes.c_char_p
		vectorArray: ctypes.POINTER(sfGlslVec2)
		length: ctypes.c_ulonglong
	Returns:
		None
	'''
	return Loader.GRAPHICS.sfShader_setVec2UniformArray(shader, name, vectorArray, length)


Loader.GRAPHICS.sfShader_setVec3UniformArray.restype = None
Loader.GRAPHICS.sfShader_setVec3UniformArray.argtypes = [ctypes.POINTER(sfShader), ctypes.c_char_p, ctypes.POINTER(sfGlslVec3), ctypes.c_ulonglong]

def sfShader_setVec3UniformArray(shader, name, vectorArray, length):	
	'''
	Args:
		shader: ctypes.POINTER(sfShader)
		name: ctypes.c_char_p
		vectorArray: ctypes.POINTER(sfGlslVec3)
		length: ctypes.c_ulonglong
	Returns:
		None
	'''
	return Loader.GRAPHICS.sfShader_setVec3UniformArray(shader, name, vectorArray, length)


Loader.GRAPHICS.sfShader_setVec4UniformArray.restype = None
Loader.GRAPHICS.sfShader_setVec4UniformArray.argtypes = [ctypes.POINTER(sfShader), ctypes.c_char_p, ctypes.POINTER(sfGlslVec4), ctypes.c_ulonglong]

def sfShader_setVec4UniformArray(shader, name, vectorArray, length):	
	'''
	Args:
		shader: ctypes.POINTER(sfShader)
		name: ctypes.c_char_p
		vectorArray: ctypes.POINTER(sfGlslVec4)
		length: ctypes.c_ulonglong
	Returns:
		None
	'''
	return Loader.GRAPHICS.sfShader_setVec4UniformArray(shader, name, vectorArray, length)


Loader.GRAPHICS.sfShader_setMat3UniformArray.restype = None
Loader.GRAPHICS.sfShader_setMat3UniformArray.argtypes = [ctypes.POINTER(sfShader), ctypes.c_char_p, ctypes.POINTER(sfGlslMat3), ctypes.c_ulonglong]

def sfShader_setMat3UniformArray(shader, name, matrixArray, length):	
	'''
	Args:
		shader: ctypes.POINTER(sfShader)
		name: ctypes.c_char_p
		matrixArray: ctypes.POINTER(sfGlslMat3)
		length: ctypes.c_ulonglong
	Returns:
		None
	'''
	return Loader.GRAPHICS.sfShader_setMat3UniformArray(shader, name, matrixArray, length)


Loader.GRAPHICS.sfShader_setMat4UniformArray.restype = None
Loader.GRAPHICS.sfShader_setMat4UniformArray.argtypes = [ctypes.POINTER(sfShader), ctypes.c_char_p, ctypes.POINTER(sfGlslMat4), ctypes.c_ulonglong]

def sfShader_setMat4UniformArray(shader, name, matrixArray, length):	
	'''
	Args:
		shader: ctypes.POINTER(sfShader)
		name: ctypes.c_char_p
		matrixArray: ctypes.POINTER(sfGlslMat4)
		length: ctypes.c_ulonglong
	Returns:
		None
	'''
	return Loader.GRAPHICS.sfShader_setMat4UniformArray(shader, name, matrixArray, length)


Loader.GRAPHICS.sfShader_getNativeHandle.restype = ctypes.c_uint
Loader.GRAPHICS.sfShader_getNativeHandle.argtypes = [ctypes.POINTER(sfShader)]

def sfShader_getNativeHandle(shader):	
	'''
	Args:
		shader: ctypes.POINTER(sfShader)
	Returns:
		ctypes.c_uint
	'''
	return Loader.GRAPHICS.sfShader_getNativeHandle(shader)


Loader.GRAPHICS.sfShader_bind.restype = None
Loader.GRAPHICS.sfShader_bind.argtypes = [ctypes.POINTER(sfShader)]

def sfShader_bind(shader):	
	'''
	Args:
		shader: ctypes.POINTER(sfShader)
	Returns:
		None
	'''
	return Loader.GRAPHICS.sfShader_bind(shader)


Loader.GRAPHICS.sfShader_isAvailable.restype = ctypes.c_int

def sfShader_isAvailable():	
	'''
	Args:
		void: None
	Returns:
		ctypes.c_int
	'''
	return Loader.GRAPHICS.sfShader_isAvailable()


Loader.GRAPHICS.sfShader_isGeometryAvailable.restype = ctypes.c_int

def sfShader_isGeometryAvailable():
	'''
	Args:
		void: None
	Returns:
		ctypes.c_int
	'''
	return Loader.GRAPHICS.sfShader_isGeometryAvailable()
