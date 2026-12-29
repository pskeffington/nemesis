"""Inventory an isolated, already extracted trusted EROFS tree without logging contents."""
import hashlib
import json
import os
from pathlib import Path
import stat
import sys


def records(root):
    links = {}
    for base, dirs, files in os.walk(root, onerror=fail):
        dirs.sort()
        for name in sorted(dirs + files):
            path = Path(base, name)
            row = path.lstat()
            key = path.relative_to(root).as_posix()
            content = None
            hardlink = None
            if stat.S_ISREG(row.st_mode):
                with path.open('rb') as f:
                    content = hashlib.file_digest(f, 'sha256').hexdigest()
                if row.st_nlink > 1:
                    hardlink = links.setdefault((row.st_dev, row.st_ino), key)
            elif stat.S_ISLNK(row.st_mode):
                content = hashlib.sha256(os.fsencode(os.readlink(path))).hexdigest()
            attrs = {k: hashlib.sha256(os.getxattr(path, k, follow_symlinks=False)).hexdigest()
                     for k in sorted(os.listxattr(path, follow_symlinks=False))}
            yield [key, row.st_mode, row.st_uid, row.st_gid, row.st_rdev, hardlink, attrs, content]


def fail(error):
    raise error


if __name__ == '__main__':
    for record in records(Path(sys.argv[1])):
        print(json.dumps(record, ensure_ascii=True, separators=(',', ':')))
