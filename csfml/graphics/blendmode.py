import ctypes


class sfBlendFactor:
	sfBlendFactorZero                = 0
	sfBlendFactorOne                 = 1
	sfBlendFactorSrcColor            = 2
	sfBlendFactorOneMinusSrcColor    = 3
	sfBlendFactorDstColor            = 4
	sfBlendFactorOneMinusDstColor    = 5
	sfBlendFactorSrcAlpha            = 6
	sfBlendFactorOneMinusSrcAlpha    = 7
	sfBlendFactorDstAlpha            = 8
	sfBlendFactorOneMinusDstAlpha    = 9


class sfBlendEquation:
    sfBlendEquationAdd              = 0  # Pixel = Src * SrcFactor + Dst * DstFactor
    sfBlendEquationSubtract         = 1  # Pixel = Src * SrcFactor - Dst * DstFactor
    sfBlendEquationReverseSubtract  = 2  # Pixel = Dst * DstFactor - Src * SrcFactor
    sfBlendEquationMin              = 3  # Pixel = min(Dst, Src)
    sfBlendEquationMax              = 4  # Pixel = max(Dst, Src)


class sfBlendMode(ctypes.Structure):
	_fields_ = [
		("colorSrcFactor", ctypes.c_int),
		("colorDstFactor", ctypes.c_int),
		("colorEquation", ctypes.c_int),
		("alphaSrcFactor", ctypes.c_int),
		("alphaDstFactor", ctypes.c_int),
		("alphaEquation", ctypes.c_int),
	]
