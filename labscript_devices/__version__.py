import os
from pathlib import Path
try:
    import importlib.metadata as importlib_metadata
except ImportError:
    import importlib_metadata

root = Path(__file__).parent.parent
# Local change: asking git for the version runs 5 git commands per import, and every
# BLACS worker imports this, so starting BLACS without a console flashed dozens of
# console windows. Use the installed version unless LABSCRIPT_DEVICES_GIT_VERSION=1.
if (root / '.git').is_dir() and os.getenv("LABSCRIPT_DEVICES_GIT_VERSION") == "1":
    from setuptools_scm import get_version
    __version__ = get_version(
        root,
        version_scheme=os.getenv("SCM_VERSION_SCHEME", "release-branch-semver"),
        local_scheme=os.getenv("SCM_LOCAL_SCHEME", "node-and-date"),
    )
else:
    try:
        __version__ = importlib_metadata.version(__package__)
    except importlib_metadata.PackageNotFoundError:
        __version__ = None
