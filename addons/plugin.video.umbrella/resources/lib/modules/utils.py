# -*- coding: utf-8 -*-
"""
	Umbrella Add-on
"""

from json import loads as jsloads


def json_load_as_str(file_handle):
	return byteify(jsloads(file_handle, object_hook=byteify), ignore_dicts=True)

def json_loads_as_str(json_text):
	return byteify(jsloads(json_text, object_hook=byteify), ignore_dicts=True)

def byteify(data, ignore_dicts=False):
	if isinstance(data, str):
		return data
	if isinstance(data, list):
		return [byteify(item, ignore_dicts=True) for item in data]
	if isinstance(data, dict) and not ignore_dicts:
		return dict([(byteify(key, ignore_dicts=True), byteify(value, ignore_dicts=True)) for key, value in iter(data.items())])
	return data

def is_local_url(url):
	"""True for a private or loopback address, where a self-signed certificate is normal (Plex)."""
	from ipaddress import ip_address
	from urllib.parse import urlparse
	host = urlparse(url).hostname or ''
	try: return not ip_address(host).is_global
	except ValueError: return host == 'localhost'
