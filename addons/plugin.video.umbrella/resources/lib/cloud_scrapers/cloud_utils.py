# -*- coding: utf-8 -*-
# created by Umbrella (updated 11-12-2021)
"""
	Umbrella Add-on
"""

from functools import lru_cache
import re
from resources.lib.modules import cleantitle


def aliases_to_array(aliases, filter=None):
	try:
		if all(isinstance(x, str) for x in aliases): return aliases
		if not filter: filter = []
		if isinstance(filter, str): filter = [filter]
		return [x.get('title') for x in aliases if not filter or x.get('country') in filter]
	except:
		from resources.lib.modules import log_utils
		log_utils.error()
		return []

@lru_cache(maxsize=512)
def _clean_title(title):
	return cleantitle.get(title.replace('&', 'and')) if title else None

def cloud_check_title(title, aliases, release_title):
	try:
		names = []
		for item in list(aliases_to_array(aliases) or []) + [title]:
			clean = _clean_title(item)
			if clean and clean not in names: names.append(clean)
		release_title = release_title.replace('&', 'and')
		base = cleantitle.get(re.split(r'(?:19|20)[0-9]{2}', release_title)[0]) or '' # split by 4 digit year
		if any(name in base for name in names): return True
		# The split cuts titles that contain a year themselves (1917, Blade Runner 2049).
		year_names = [name for name in names if re.search(r'(?:19|20)[0-9]{2}', name)]
		if not year_names: return False
		full = cleantitle.get(release_title) or ''
		parts = [cleantitle.get(part) or '' for part in release_title.split('/')]
		return any(any(part.startswith(name) for part in parts) if name.isdigit() else name in full for name in year_names)
	except:
		from resources.lib.modules import log_utils
		log_utils.error()
		return False

def release_title_format(release_title):
	try:
		release_title = release_title.lower().replace("'", "").lstrip('.').rstrip('.')
		fmt = '.%s.' % re.sub(r'[^a-z0-9-~]+', '.', release_title).replace('.-.', '-').replace('-.', '-').replace('.-', '-').replace('--', '-')
		return fmt
	except:
		from resources.lib.modules import log_utils
		log_utils.error()
		return release_title

	def abbrev_title(title):
		try:
			split_title = title.split(' ')
			if len(split_title) == 1: return title
			abbrev_title = ''.join([i[:1] for i in split_title])
			return abbrev_title
		except:
			from resources.lib.modules import log_utils
			log_utils.error()
			return title

def extras_filter():
	return ('sample', 'extra', 'deleted', 'unused', 'footage', 'inside', 'blooper', 'making.of', 'feature', 'featurette', 'behind.the.scenes', 'trailer')