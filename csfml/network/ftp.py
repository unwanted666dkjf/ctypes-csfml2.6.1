import ctypes

from .types import (
    sfFtp,
    sfFtpResponse,
    sfFtpListingResponse,
    sfFtpDirectoryResponse,
)
from .ipaddress import sfIpAddress

from ..loader import Loader
from ..system.time import sfTime


class sfFtpTransferMode:
	sfFtpBinary = 0		# Binary mode (file is transferred as a sequence of bytes)
	sfFtpAscii  = 1		# Text mode using ASCII encoding
	sfFtpEbcdic = 2		# Text mode using EBCDIC encoding


class sfFtpStatus:
	# 1xx: the requested action is being initiated,
	# expect another reply before proceeding with a new command
	sfFtpRestartMarkerReply          = 110	# Restart marker reply
	sfFtpServiceReadySoon            = 120	# Service ready in N minutes
	sfFtpDataConnectionAlreadyOpened = 125	# Data connection already opened, transfer starting
	sfFtpOpeningDataConnection       = 150	# File status ok, about to open data connection

	# 2xx: the requested action has been successfully completed
	sfFtpOk                          = 200	# Command ok
	sfFtpPointlessCommand            = 202	# Command not implemented
	sfFtpSystemStatus                = 211	# System status, or system help reply
	sfFtpDirectoryStatus             = 212	# Directory status
	sfFtpFileStatus                  = 213	# File status
	sfFtpHelpMessage                 = 214	# Help message
	sfFtpSystemType                  = 215	# NAME system type, where NAME is an official system name from the list in the Assigned Numbers document
	sfFtpServiceReady                = 220	# Service ready for new user
	sfFtpClosingConnection           = 221	# Service closing control connection
	sfFtpDataConnectionOpened        = 225	# Data connection open, no transfer in progress
	sfFtpClosingDataConnection       = 226	# Closing data connection, requested file action successful
	sfFtpEnteringPassiveMode         = 227	# Entering passive mode
	sfFtpLoggedIn                    = 230	# User logged in, proceed. Logged out if appropriate
	sfFtpFileActionOk                = 250	# Requested file action ok
	sfFtpDirectoryOk                 = 257	# PATHNAME created

	# 3xx: the command has been accepted, but the requested action
	# is dormant, pending receipt of further information
	sfFtpNeedPassword       = 331	# User name ok, need password
	sfFtpNeedAccountToLogIn = 332	# Need account for login
	sfFtpNeedInformation    = 350	# Requested file action pending further information

	# 4xx: the command was not accepted and the requested action did not take place,
	# but the error condition is temporary and the action may be requested again
	sfFtpServiceUnavailable        = 421	# Service not available, closing control connection
	sfFtpDataConnectionUnavailable = 425	# Can't open data connection
	sfFtpTransferAborted           = 426	# Connection closed, transfer aborted
	sfFtpFileActionAborted         = 450	# Requested file action not taken
	sfFtpLocalError                = 451	# Requested action aborted, local error in processing
	sfFtpInsufficientStorageSpace  = 452	# Requested action not taken; insufficient storage space in system, file unavailable

	# 5xx: the command was not accepted and
	# the requested action did not take place
	sfFtpCommandUnknown          = 500	# Syntax error, command unrecognized
	sfFtpParametersUnknown       = 501	# Syntax error in parameters or arguments
	sfFtpCommandNotImplemented   = 502	# Command not implemented
	sfFtpBadCommandSequence      = 503	# Bad sequence of commands
	sfFtpParameterNotImplemented = 504	# Command not implemented for that parameter
	sfFtpNotLoggedIn             = 530	# Not logged in
	sfFtpNeedAccountToStore      = 532	# Need account for storing files
	sfFtpFileUnavailable         = 550	# Requested action not taken, file unavailable
	sfFtpPageTypeUnknown         = 551	# Requested action aborted, page type unknown
	sfFtpNotEnoughMemory         = 552	# Requested file action aborted, exceeded storage allocation
	sfFtpFilenameNotAllowed      = 553	# Requested action not taken, file name not allowed

	# 10xx: SFML custom codes
	sfFtpInvalidResponse  = 1000	# Response is not a valid FTP one
	sfFtpConnectionFailed = 1001	# Connection with server failed
	sfFtpConnectionClosed = 1002	# Connection with server closed
	sfFtpInvalidFile      = 1003	# Invalid file to upload / download


Loader.NETWORK.sfFtpListingResponse_destroy.restype = None
Loader.NETWORK.sfFtpListingResponse_destroy.argtypes = [ctypes.POINTER(sfFtpListingResponse)]

def sfFtpListingResponse_destroy(ftpListingResponse):	
	'''
	Args:
		ftpListingResponse: ctypes.POINTER(sfFtpListingResponse)
	Returns:
		None
	'''
	return Loader.NETWORK.sfFtpListingResponse_destroy(ftpListingResponse)


Loader.NETWORK.sfFtpListingResponse_isOk.restype = ctypes.c_int
Loader.NETWORK.sfFtpListingResponse_isOk.argtypes = [ctypes.POINTER(sfFtpListingResponse)]

def sfFtpListingResponse_isOk(ftpListingResponse):	
	'''
	Args:
		ftpListingResponse: ctypes.POINTER(sfFtpListingResponse)
	Returns:
		ctypes.c_int
	'''
	return Loader.NETWORK.sfFtpListingResponse_isOk(ftpListingResponse)


Loader.NETWORK.sfFtpListingResponse_getStatus.restype = ctypes.c_int
Loader.NETWORK.sfFtpListingResponse_getStatus.argtypes = [ctypes.POINTER(sfFtpListingResponse)]

def sfFtpListingResponse_getStatus(ftpListingResponse):	
	'''
	Args:
		ftpListingResponse: ctypes.POINTER(sfFtpListingResponse)
	Returns:
		ctypes.c_int
	'''
	return Loader.NETWORK.sfFtpListingResponse_getStatus(ftpListingResponse)


Loader.NETWORK.sfFtpListingResponse_getMessage.restype = ctypes.c_char_p
Loader.NETWORK.sfFtpListingResponse_getMessage.argtypes = [ctypes.POINTER(sfFtpListingResponse)]

def sfFtpListingResponse_getMessage(ftpListingResponse):	
	'''
	Args:
		ftpListingResponse: ctypes.POINTER(sfFtpListingResponse)
	Returns:
		ctypes.c_char_p
	'''
	return Loader.NETWORK.sfFtpListingResponse_getMessage(ftpListingResponse)


Loader.NETWORK.sfFtpListingResponse_getCount.restype = ctypes.c_ulonglong
Loader.NETWORK.sfFtpListingResponse_getCount.argtypes = [ctypes.POINTER(sfFtpListingResponse)]

def sfFtpListingResponse_getCount(ftpListingResponse):	
	'''
	Args:
		ftpListingResponse: ctypes.POINTER(sfFtpListingResponse)
	Returns:
		ctypes.c_ulonglong
	'''
	return Loader.NETWORK.sfFtpListingResponse_getCount(ftpListingResponse)


Loader.NETWORK.sfFtpListingResponse_getName.restype = ctypes.c_char_p
Loader.NETWORK.sfFtpListingResponse_getName.argtypes = [ctypes.POINTER(sfFtpListingResponse), ctypes.c_ulonglong]

def sfFtpListingResponse_getName(ftpListingResponse, index):	
	'''
	Args:
		ftpListingResponse: ctypes.POINTER(sfFtpListingResponse)
		index: ctypes.c_ulonglong
	Returns:
		ctypes.c_char_p
	'''
	return Loader.NETWORK.sfFtpListingResponse_getName(ftpListingResponse, index)


Loader.NETWORK.sfFtpDirectoryResponse_destroy.restype = None
Loader.NETWORK.sfFtpDirectoryResponse_destroy.argtypes = [ctypes.POINTER(sfFtpDirectoryResponse)]

def sfFtpDirectoryResponse_destroy(ftpDirectoryResponse):	
	'''
	Args:
		ftpDirectoryResponse: ctypes.POINTER(sfFtpDirectoryResponse)
	Returns:
		None
	'''
	return Loader.NETWORK.sfFtpDirectoryResponse_destroy(ftpDirectoryResponse)


Loader.NETWORK.sfFtpDirectoryResponse_isOk.restype = ctypes.c_int
Loader.NETWORK.sfFtpDirectoryResponse_isOk.argtypes = [ctypes.POINTER(sfFtpDirectoryResponse)]

def sfFtpDirectoryResponse_isOk(ftpDirectoryResponse):	
	'''
	Args:
		ftpDirectoryResponse: ctypes.POINTER(sfFtpDirectoryResponse)
	Returns:
		ctypes.c_int
	'''
	return Loader.NETWORK.sfFtpDirectoryResponse_isOk(ftpDirectoryResponse)


Loader.NETWORK.sfFtpDirectoryResponse_getStatus.restype = ctypes.c_int
Loader.NETWORK.sfFtpDirectoryResponse_getStatus.argtypes = [ctypes.POINTER(sfFtpDirectoryResponse)]

def sfFtpDirectoryResponse_getStatus(ftpDirectoryResponse):	
	'''
	Args:
		ftpDirectoryResponse: ctypes.POINTER(sfFtpDirectoryResponse)
	Returns:
		ctypes.c_int
	'''
	return Loader.NETWORK.sfFtpDirectoryResponse_getStatus(ftpDirectoryResponse)


Loader.NETWORK.sfFtpDirectoryResponse_getMessage.restype = ctypes.c_char_p
Loader.NETWORK.sfFtpDirectoryResponse_getMessage.argtypes = [ctypes.POINTER(sfFtpDirectoryResponse)]

def sfFtpDirectoryResponse_getMessage(ftpDirectoryResponse):	
	'''
	Args:
		ftpDirectoryResponse: ctypes.POINTER(sfFtpDirectoryResponse)
	Returns:
		ctypes.c_char_p
	'''
	return Loader.NETWORK.sfFtpDirectoryResponse_getMessage(ftpDirectoryResponse)


Loader.NETWORK.sfFtpDirectoryResponse_getDirectory.restype = ctypes.c_char_p
Loader.NETWORK.sfFtpDirectoryResponse_getDirectory.argtypes = [ctypes.POINTER(sfFtpDirectoryResponse)]

def sfFtpDirectoryResponse_getDirectory(ftpDirectoryResponse):	
	'''
	Args:
		ftpDirectoryResponse: ctypes.POINTER(sfFtpDirectoryResponse)
	Returns:
		ctypes.c_char_p
	'''
	return Loader.NETWORK.sfFtpDirectoryResponse_getDirectory(ftpDirectoryResponse)


Loader.NETWORK.sfFtpResponse_destroy.restype = None
Loader.NETWORK.sfFtpResponse_destroy.argtypes = [ctypes.POINTER(sfFtpResponse)]

def sfFtpResponse_destroy(ftpResponse):	
	'''
	Args:
		ftpResponse: ctypes.POINTER(sfFtpResponse)
	Returns:
		None
	'''
	return Loader.NETWORK.sfFtpResponse_destroy(ftpResponse)


Loader.NETWORK.sfFtpResponse_isOk.restype = ctypes.c_int
Loader.NETWORK.sfFtpResponse_isOk.argtypes = [ctypes.POINTER(sfFtpResponse)]

def sfFtpResponse_isOk(ftpResponse):	
	'''
	Args:
		ftpResponse: ctypes.POINTER(sfFtpResponse)
	Returns:
		ctypes.c_int
	'''
	return Loader.NETWORK.sfFtpResponse_isOk(ftpResponse)


Loader.NETWORK.sfFtpResponse_getStatus.restype = ctypes.c_int
Loader.NETWORK.sfFtpResponse_getStatus.argtypes = [ctypes.POINTER(sfFtpResponse)]

def sfFtpResponse_getStatus(ftpResponse):	
	'''
	Args:
		ftpResponse: ctypes.POINTER(sfFtpResponse)
	Returns:
		ctypes.c_int
	'''
	return Loader.NETWORK.sfFtpResponse_getStatus(ftpResponse)


Loader.NETWORK.sfFtpResponse_getMessage.restype = ctypes.c_char_p
Loader.NETWORK.sfFtpResponse_getMessage.argtypes = [ctypes.POINTER(sfFtpResponse)]

def sfFtpResponse_getMessage(ftpResponse):	
	'''
	Args:
		ftpResponse: ctypes.POINTER(sfFtpResponse)
	Returns:
		ctypes.c_char_p
	'''
	return Loader.NETWORK.sfFtpResponse_getMessage(ftpResponse)


Loader.NETWORK.sfFtp_create.restype = ctypes.POINTER(sfFtp)

def sfFtp_create():	
	'''
	Args:
		void: None
	Returns:
		ctypes.POINTER(sfFtp)
	'''
	return Loader.NETWORK.sfFtp_create()


Loader.NETWORK.sfFtp_destroy.restype = None
Loader.NETWORK.sfFtp_destroy.argtypes = [ctypes.POINTER(sfFtp)]

def sfFtp_destroy(ftp):	
	'''
	Args:
		ftp: ctypes.POINTER(sfFtp)
	Returns:
		None
	'''
	return Loader.NETWORK.sfFtp_destroy(ftp)


Loader.NETWORK.sfFtp_connect.restype = ctypes.POINTER(sfFtpResponse)
Loader.NETWORK.sfFtp_connect.argtypes = [ctypes.POINTER(sfFtp), sfIpAddress, ctypes.c_ushort, sfTime]

def sfFtp_connect(ftp, server, port, timeout):	
	'''
	Args:
		ftp: ctypes.POINTER(sfFtp)
		server: sfIpAddress
		port: ctypes.c_ushort
		timeout: sfTime
	Returns:
		ctypes.POINTER(sfFtpResponse)
	'''
	return Loader.NETWORK.sfFtp_connect(ftp, server, port, timeout)


Loader.NETWORK.sfFtp_loginAnonymous.restype = ctypes.POINTER(sfFtpResponse)
Loader.NETWORK.sfFtp_loginAnonymous.argtypes = [ctypes.POINTER(sfFtp)]

def sfFtp_loginAnonymous(ftp):	
	'''
	Args:
		ftp: ctypes.POINTER(sfFtp)
	Returns:
		ctypes.POINTER(sfFtpResponse)
	'''
	return Loader.NETWORK.sfFtp_loginAnonymous(ftp)


Loader.NETWORK.sfFtp_login.restype = ctypes.POINTER(sfFtpResponse)
Loader.NETWORK.sfFtp_login.argtypes = [ctypes.POINTER(sfFtp), ctypes.c_char_p, ctypes.c_char_p]

def sfFtp_login(ftp, name, password):	
	'''
	Args:
		ftp: ctypes.POINTER(sfFtp)
		name: ctypes.c_char_p
		password: ctypes.c_char_p
	Returns:
		ctypes.POINTER(sfFtpResponse)
	'''
	return Loader.NETWORK.sfFtp_login(ftp, name, password)


Loader.NETWORK.sfFtp_disconnect.restype = ctypes.POINTER(sfFtpResponse)
Loader.NETWORK.sfFtp_disconnect.argtypes = [ctypes.POINTER(sfFtp)]

def sfFtp_disconnect(ftp):	
	'''
	Args:
		ftp: ctypes.POINTER(sfFtp)
	Returns:
		ctypes.POINTER(sfFtpResponse)
	'''
	return Loader.NETWORK.sfFtp_disconnect(ftp)


Loader.NETWORK.sfFtp_keepAlive.restype = ctypes.POINTER(sfFtpResponse)
Loader.NETWORK.sfFtp_keepAlive.argtypes = [ctypes.POINTER(sfFtp)]

def sfFtp_keepAlive(ftp):	
	'''
	Args:
		ftp: ctypes.POINTER(sfFtp)
	Returns:
		ctypes.POINTER(sfFtpResponse)
	'''
	return Loader.NETWORK.sfFtp_keepAlive(ftp)


Loader.NETWORK.sfFtp_getWorkingDirectory.restype = ctypes.POINTER(sfFtpDirectoryResponse)
Loader.NETWORK.sfFtp_getWorkingDirectory.argtypes = [ctypes.POINTER(sfFtp)]

def sfFtp_getWorkingDirectory(ftp):	
	'''
	Args:
		ftp: ctypes.POINTER(sfFtp)
	Returns:
		ctypes.POINTER(sfFtpDirectoryResponse)
	'''
	return Loader.NETWORK.sfFtp_getWorkingDirectory(ftp)


Loader.NETWORK.sfFtp_getDirectoryListing.restype = ctypes.POINTER(sfFtpListingResponse)
Loader.NETWORK.sfFtp_getDirectoryListing.argtypes = [ctypes.POINTER(sfFtp), ctypes.c_char_p]

def sfFtp_getDirectoryListing(ftp, directory):	
	'''
	Args:
		ftp: ctypes.POINTER(sfFtp)
		directory: ctypes.c_char_p
	Returns:
		ctypes.POINTER(sfFtpListingResponse)
	'''
	return Loader.NETWORK.sfFtp_getDirectoryListing(ftp, directory)


Loader.NETWORK.sfFtp_changeDirectory.restype = ctypes.POINTER(sfFtpResponse)
Loader.NETWORK.sfFtp_changeDirectory.argtypes = [ctypes.POINTER(sfFtp), ctypes.c_char_p]

def sfFtp_changeDirectory(ftp, directory):	
	'''
	Args:
		ftp: ctypes.POINTER(sfFtp)
		directory: ctypes.c_char_p
	Returns:
		ctypes.POINTER(sfFtpResponse)
	'''
	return Loader.NETWORK.sfFtp_changeDirectory(ftp, directory)


Loader.NETWORK.sfFtp_parentDirectory.restype = ctypes.POINTER(sfFtpResponse)
Loader.NETWORK.sfFtp_parentDirectory.argtypes = [ctypes.POINTER(sfFtp)]

def sfFtp_parentDirectory(ftp):	
	'''
	Args:
		ftp: ctypes.POINTER(sfFtp)
	Returns:
		ctypes.POINTER(sfFtpResponse)
	'''
	return Loader.NETWORK.sfFtp_parentDirectory(ftp)


Loader.NETWORK.sfFtp_createDirectory.restype = ctypes.POINTER(sfFtpResponse)
Loader.NETWORK.sfFtp_createDirectory.argtypes = [ctypes.POINTER(sfFtp), ctypes.c_char_p]

def sfFtp_createDirectory(ftp, name):	
	'''
	Args:
		ftp: ctypes.POINTER(sfFtp)
		name: ctypes.c_char_p
	Returns:
		ctypes.POINTER(sfFtpResponse)
	'''
	return Loader.NETWORK.sfFtp_createDirectory(ftp, name)


Loader.NETWORK.sfFtp_deleteDirectory.restype = ctypes.POINTER(sfFtpResponse)
Loader.NETWORK.sfFtp_deleteDirectory.argtypes = [ctypes.POINTER(sfFtp), ctypes.c_char_p]

def sfFtp_deleteDirectory(ftp, name):	
	'''
	Args:
		ftp: ctypes.POINTER(sfFtp)
		name: ctypes.c_char_p
	Returns:
		ctypes.POINTER(sfFtpResponse)
	'''
	return Loader.NETWORK.sfFtp_deleteDirectory(ftp, name)


Loader.NETWORK.sfFtp_renameFile.restype = ctypes.POINTER(sfFtpResponse)
Loader.NETWORK.sfFtp_renameFile.argtypes = [ctypes.POINTER(sfFtp), ctypes.c_char_p, ctypes.c_char_p]

def sfFtp_renameFile(ftp, file, newName):	
	'''
	Args:
		ftp: ctypes.POINTER(sfFtp)
		file: ctypes.c_char_p
		newName: ctypes.c_char_p
	Returns:
		ctypes.POINTER(sfFtpResponse)
	'''
	return Loader.NETWORK.sfFtp_renameFile(ftp, file, newName)


Loader.NETWORK.sfFtp_deleteFile.restype = ctypes.POINTER(sfFtpResponse)
Loader.NETWORK.sfFtp_deleteFile.argtypes = [ctypes.POINTER(sfFtp), ctypes.c_char_p]

def sfFtp_deleteFile(ftp, name):	
	'''
	Args:
		ftp: ctypes.POINTER(sfFtp)
		name: ctypes.c_char_p
	Returns:
		ctypes.POINTER(sfFtpResponse)
	'''
	return Loader.NETWORK.sfFtp_deleteFile(ftp, name)


Loader.NETWORK.sfFtp_download.restype = ctypes.POINTER(sfFtpResponse)
Loader.NETWORK.sfFtp_download.argtypes = [ctypes.POINTER(sfFtp), ctypes.c_char_p, ctypes.c_char_p, ctypes.c_int]

def sfFtp_download(ftp, remoteFile, localPath, mode):	
	'''
	Args:
		ftp: ctypes.POINTER(sfFtp)
		remoteFile: ctypes.c_char_p
		localPath: ctypes.c_char_p
		mode: ctypes.c_int
	Returns:
		ctypes.POINTER(sfFtpResponse)
	'''
	return Loader.NETWORK.sfFtp_download(ftp, remoteFile, localPath, mode)


Loader.NETWORK.sfFtp_upload.restype = ctypes.POINTER(sfFtpResponse)
Loader.NETWORK.sfFtp_upload.argtypes = [ctypes.POINTER(sfFtp), ctypes.c_char_p, ctypes.c_char_p, ctypes.c_int, ctypes.c_int]

def sfFtp_upload(ftp, localFile, remotePath, mode, append):	
	'''
	Args:
		ftp: ctypes.POINTER(sfFtp)
		localFile: ctypes.c_char_p
		remotePath: ctypes.c_char_p
		mode: ctypes.c_int
		append: ctypes.c_int
	Returns:
		ctypes.POINTER(sfFtpResponse)
	'''
	return Loader.NETWORK.sfFtp_upload(ftp, localFile, remotePath, mode, append)


Loader.NETWORK.sfFtp_sendCommand.restype = ctypes.POINTER(sfFtpResponse)
Loader.NETWORK.sfFtp_sendCommand.argtypes = [ctypes.POINTER(sfFtp), ctypes.c_char_p, ctypes.c_char_p]

def sfFtp_sendCommand(ftp, command, parameter):	
	'''
	Args:
		ftp: ctypes.POINTER(sfFtp)
		command: ctypes.c_char_p
		parameter: ctypes.c_char_p
	Returns:
		ctypes.POINTER(sfFtpResponse)
	'''
	return Loader.NETWORK.sfFtp_sendCommand(ftp, command, parameter)

