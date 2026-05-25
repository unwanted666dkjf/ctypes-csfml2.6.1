import ctypes

from .types import (
	sfHttp,
	sfHttpRequest,
	sfHttpResponse
)

from ..loader import Loader
from ..system.time import sfTime


class sfHttpMethod:
	sfHttpGet    = 0		# Request in get mode, standard method to retrieve a page
	sfHttpPost   = 1		# Request in post mode, usually to send data to a page
	sfHttpHead   = 2		# Request a page's header only
	sfHttpPut    = 3		# Request in put mode, useful for a REST API
	sfHttpDelete = 4		# Request in delete mode, useful for a REST API


class sfHttpStatus:
	# 2xx: success
	sfHttpOk             = 200	# Most common code returned when operation was successful
	sfHttpCreated        = 201	# The resource has successfully been created
	sfHttpAccepted       = 202	# The request has been accepted, but will be processed later by the server
	sfHttpNoContent      = 204	# Sent when the server didn't send any data in return
	sfHttpResetContent   = 205	# The server informs the client that it should clear the view (form) that caused the request to be sent
	sfHttpPartialContent = 206	# The server has sent a part of the resource, as a response to a partial GET request

	# 3xx: redirection
	sfHttpMultipleChoices  = 300	# The requested page can be accessed from several locations
	sfHttpMovedPermanently = 301	# The requested page has permanently moved to a new location
	sfHttpMovedTemporarily = 302	# The requested page has temporarily moved to a new location
	sfHttpNotModified      = 304	# For conditional requests, means the requested page hasn't changed and doesn't need to be refreshed

	# 4xx: client error
	sfHttpBadRequest          = 400	# The server couldn't understand the request (syntax error)
	sfHttpUnauthorized        = 401	# The requested page needs an authentication to be accessed
	sfHttpForbidden           = 403	# The requested page cannot be accessed at all, even with authentication
	sfHttpNotFound            = 404	# The requested page doesn't exist
	sfHttpRangeNotSatisfiable = 407	# The server can't satisfy the partial GET request (with a "Range" header field)

	# 5xx: server error
	sfHttpInternalServerError = 500	# The server encountered an unexpected error
	sfHttpNotImplemented      = 501	# The server doesn't implement a requested feature
	sfHttpBadGateway          = 502	# The gateway server has received an error from the source server
	sfHttpServiceNotAvailable = 503	# The server is temporarily unavailable (overloaded, in maintenance, ...)
	sfHttpGatewayTimeout      = 504	# The gateway server couldn't receive a response from the source server
	sfHttpVersionNotSupported = 505	# The server doesn't support the requested HTTP version

	# 10xx: SFML custom codes
	sfHttpInvalidResponse  = 1000	# Response is not a valid HTTP one
	sfHttpConnectionFailed = 1001	# Connection with server failed


Loader.NETWORK.sfHttpRequest_create.restype = ctypes.POINTER(sfHttpRequest)

def sfHttpRequest_create():	
	'''
	Args:
		void: None
	Returns:
		ctypes.POINTER(sfHttpRequest)
	'''
	return Loader.NETWORK.sfHttpRequest_create()


Loader.NETWORK.sfHttpRequest_destroy.restype = None
Loader.NETWORK.sfHttpRequest_destroy.argtypes = [ctypes.POINTER(sfHttpRequest)]

def sfHttpRequest_destroy(httpRequest):	
	'''
	Args:
		httpRequest: ctypes.POINTER(sfHttpRequest)
	Returns:
		None
	'''
	return Loader.NETWORK.sfHttpRequest_destroy(httpRequest)


Loader.NETWORK.sfHttpRequest_setField.restype = None
Loader.NETWORK.sfHttpRequest_setField.argtypes = [ctypes.POINTER(sfHttpRequest), ctypes.c_char_p, ctypes.c_char_p]

def sfHttpRequest_setField(httpRequest, field, value):	
	'''
	Args:
		httpRequest: ctypes.POINTER(sfHttpRequest)
		field: ctypes.c_char_p
		value: ctypes.c_char_p
	Returns:
		None
	'''
	return Loader.NETWORK.sfHttpRequest_setField(httpRequest, field, value)


Loader.NETWORK.sfHttpRequest_setMethod.restype = None
Loader.NETWORK.sfHttpRequest_setMethod.argtypes = [ctypes.POINTER(sfHttpRequest), ctypes.c_int]

def sfHttpRequest_setMethod(httpRequest, method):	
	'''
	Args:
		httpRequest: ctypes.POINTER(sfHttpRequest)
		method: ctypes.c_int
	Returns:
		None
	'''
	return Loader.NETWORK.sfHttpRequest_setMethod(httpRequest, method)


Loader.NETWORK.sfHttpRequest_setUri.restype = None
Loader.NETWORK.sfHttpRequest_setUri.argtypes = [ctypes.POINTER(sfHttpRequest), ctypes.c_char_p]

def sfHttpRequest_setUri(httpRequest, uri):	
	'''
	Args:
		httpRequest: ctypes.POINTER(sfHttpRequest)
		uri: ctypes.c_char_p
	Returns:
		None
	'''
	return Loader.NETWORK.sfHttpRequest_setUri(httpRequest, uri)


Loader.NETWORK.sfHttpRequest_setHttpVersion.restype = None
Loader.NETWORK.sfHttpRequest_setHttpVersion.argtypes = [ctypes.POINTER(sfHttpRequest), ctypes.c_uint, ctypes.c_uint]

def sfHttpRequest_setHttpVersion(httpRequest, major, minor):	
	'''
	Args:
		httpRequest: ctypes.POINTER(sfHttpRequest)
		major: ctypes.c_uint
		minor: ctypes.c_uint
	Returns:
		None
	'''
	return Loader.NETWORK.sfHttpRequest_setHttpVersion(httpRequest, major, minor)


Loader.NETWORK.sfHttpRequest_setBody.restype = None
Loader.NETWORK.sfHttpRequest_setBody.argtypes = [ctypes.POINTER(sfHttpRequest), ctypes.c_char_p]

def sfHttpRequest_setBody(httpRequest, body):	
	'''
	Args:
		httpRequest: ctypes.POINTER(sfHttpRequest)
		body: ctypes.c_char_p
	Returns:
		None
	'''
	return Loader.NETWORK.sfHttpRequest_setBody(httpRequest, body)


Loader.NETWORK.sfHttpResponse_destroy.restype = None
Loader.NETWORK.sfHttpResponse_destroy.argtypes = [ctypes.POINTER(sfHttpResponse)]

def sfHttpResponse_destroy(httpResponse):	
	'''
	Args:
		httpResponse: ctypes.POINTER(sfHttpResponse)
	Returns:
		None
	'''
	return Loader.NETWORK.sfHttpResponse_destroy(httpResponse)


Loader.NETWORK.sfHttpResponse_getField.restype = ctypes.c_char_p
Loader.NETWORK.sfHttpResponse_getField.argtypes = [ctypes.POINTER(sfHttpResponse), ctypes.c_char_p]

def sfHttpResponse_getField(httpResponse, field):	
	'''
	Args:
		httpResponse: ctypes.POINTER(sfHttpResponse)
		field: ctypes.c_char_p
	Returns:
		ctypes.c_char_p
	'''
	return Loader.NETWORK.sfHttpResponse_getField(httpResponse, field)


Loader.NETWORK.sfHttpResponse_getStatus.restype = ctypes.c_int
Loader.NETWORK.sfHttpResponse_getStatus.argtypes = [ctypes.POINTER(sfHttpResponse)]

def sfHttpResponse_getStatus(httpResponse):	
	'''
	Args:
		httpResponse: ctypes.POINTER(sfHttpResponse)
	Returns:
		ctypes.c_int
	'''
	return Loader.NETWORK.sfHttpResponse_getStatus(httpResponse)


Loader.NETWORK.sfHttpResponse_getMajorVersion.restype = ctypes.c_uint
Loader.NETWORK.sfHttpResponse_getMajorVersion.argtypes = [ctypes.POINTER(sfHttpResponse)]

def sfHttpResponse_getMajorVersion(httpResponse):	
	'''
	Args:
		httpResponse: ctypes.POINTER(sfHttpResponse)
	Returns:
		ctypes.c_uint
	'''
	return Loader.NETWORK.sfHttpResponse_getMajorVersion(httpResponse)


Loader.NETWORK.sfHttpResponse_getMinorVersion.restype = ctypes.c_uint
Loader.NETWORK.sfHttpResponse_getMinorVersion.argtypes = [ctypes.POINTER(sfHttpResponse)]

def sfHttpResponse_getMinorVersion(httpResponse):	
	'''
	Args:
		httpResponse: ctypes.POINTER(sfHttpResponse)
	Returns:
		ctypes.c_uint
	'''
	return Loader.NETWORK.sfHttpResponse_getMinorVersion(httpResponse)


Loader.NETWORK.sfHttpResponse_getBody.restype = ctypes.c_char_p
Loader.NETWORK.sfHttpResponse_getBody.argtypes = [ctypes.POINTER(sfHttpResponse)]

def sfHttpResponse_getBody(httpResponse):	
	'''
	Args:
		httpResponse: ctypes.POINTER(sfHttpResponse)
	Returns:
		ctypes.c_char_p
	'''
	return Loader.NETWORK.sfHttpResponse_getBody(httpResponse)


Loader.NETWORK.sfHttp_create.restype = ctypes.POINTER(sfHttp)

def sfHttp_create():	
	'''
	Args:
		void: None
	Returns:
		ctypes.POINTER(sfHttp)
	'''
	return Loader.NETWORK.sfHttp_create()


Loader.NETWORK.sfHttp_destroy.restype = None
Loader.NETWORK.sfHttp_destroy.argtypes = [ctypes.POINTER(sfHttp)]

def sfHttp_destroy(http):	
	'''
	Args:
		http: ctypes.POINTER(sfHttp)
	Returns:
		None
	'''
	return Loader.NETWORK.sfHttp_destroy(http)


Loader.NETWORK.sfHttp_setHost.restype = None
Loader.NETWORK.sfHttp_setHost.argtypes = [ctypes.POINTER(sfHttp), ctypes.c_char_p, ctypes.c_ushort]

def sfHttp_setHost(http, host, port):	
	'''
	Args:
		http: ctypes.POINTER(sfHttp)
		host: ctypes.c_char_p
		port: ctypes.c_ushort
	Returns:
		None
	'''
	return Loader.NETWORK.sfHttp_setHost(http, host, port)


Loader.NETWORK.sfHttp_sendRequest.restype = ctypes.POINTER(sfHttpResponse)
Loader.NETWORK.sfHttp_sendRequest.argtypes = [ctypes.POINTER(sfHttp), ctypes.POINTER(sfHttpRequest), sfTime]

def sfHttp_sendRequest(http, request, timeout):	
	'''
	Args:
		http: ctypes.POINTER(sfHttp)
		request: ctypes.POINTER(sfHttpRequest)
		timeout: sfTime
	Returns:
		ctypes.POINTER(sfHttpResponse)
	'''
	return Loader.NETWORK.sfHttp_sendRequest(http, request, timeout)
