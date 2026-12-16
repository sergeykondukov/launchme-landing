#!/usr/bin/env python3
"""Publish a stable website download from the latest versioned Sparkle item."""
import argparse
import os
import re
import shutil
import tempfile
from pathlib import Path
from urllib.parse import urlsplit
from xml.etree import ElementTree

ROOT = Path(__file__).resolve().parents[1]
DOWNLOAD_NAME = 'LaunchMe.dmg'


def build_download(root=ROOT):
    root = Path(root)
    origin = (root / 'CNAME').read_text().strip()
    item = ElementTree.parse(root / 'updates/appcast.xml').find('channel/item')
    if item is None or item.find('enclosure') is None:
        raise ValueError('Latest appcast item must contain a download enclosure')
    enclosure = item.find('enclosure')
    url = urlsplit(enclosure.get('url', ''))
    if (url.scheme != 'https' or url.netloc != origin or url.query or url.fragment
            or not re.fullmatch(r'/updates/LaunchMeDirect-\d+\.\d+\.\d+\.dmg', url.path)):
        raise ValueError('Appcast download must be a versioned LaunchMe DMG on the site origin')
    source = root / url.path.lstrip('/')
    expected = int(enclosure.get('length', '0'))
    if not source.is_file() or expected <= 0 or source.stat().st_size != expected:
        raise ValueError('Appcast download is missing or its size does not match the enclosure length')
    destination = root / 'updates' / DOWNLOAD_NAME
    # Replace atomically: an invalid feed or failed copy leaves the last alias intact.
    descriptor, name = tempfile.mkstemp(prefix='.download-', dir=destination.parent)
    os.close(descriptor)
    temporary = Path(name)
    try:
        shutil.copyfile(source, temporary)
        if temporary.stat().st_size != expected:
            raise ValueError('Incomplete download copy')
        temporary.chmod(0o644)
        temporary.replace(destination)
    finally:
        temporary.unlink(missing_ok=True)
    print(f'Website download: /updates/{DOWNLOAD_NAME} -> {url.path} ({expected} bytes)')
    return destination


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--root', type=Path, default=ROOT)
    build_download(parser.parse_args().root)
