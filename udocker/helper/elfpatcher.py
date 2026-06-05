# -*- coding: utf-8 -*-
"""ElfPatcher management and tools"""

import re
import os
import sys
import time

from udocker.genstr import is_genstr
from udocker.msg import Msg
from udocker.config import Config
from udocker.helper.hostinfo import HostInfo
from udocker.utils.uprocess import Uprocess
from udocker.utils.fileutil import FileUtil


class ElfPatcher(object):
    """Patch container executables"""

    BIN = 1
    LIB = 2
    LOADER = 4
    ABORT_ON_ERROR = 8
    ONE_SUCCESS = 16
    ONE_OUTPUT = 32

    def __init__(self, localrepo, container_id):
        self.localrepo = localrepo
        self._container_dir = \
            os.path.realpath(self.localrepo.cd_container(container_id))
        if not self._container_dir:
            raise ValueError("invalid container id")
        self._container_root = self._container_dir + "/ROOT"
        self._container_ld_so_path = self._container_dir + "/ld.so.path"
        self._container_ld_so_orig = self._container_dir + "/ld.so.orig"
        self._container_ld_libdirs = self._container_dir + "/ld.lib.dirs"
        self._container_patch_time = self._container_dir + "/patch.time"
        self._container_patch_path = self._container_dir + "/patch.path"
        self._shlib = re.compile(r"^lib\S+\.so(\.\d+)*$")
        self._uid = HostInfo.uid

    def select_patchelf(self):
        """Set patchelf executable"""
        pass

    def _replace(self, cmd, path):
        """Replace #f in cmd[] by path"""
        pass

    def _walk_fs(self, cmd, root_path, action=BIN):
        """Execute a shell command over each executable file in a given
        dir_path, action can be ABORT_ON_ERROR, return upon first success
        ONE_SUCCESS, or return upon the first non empty output. #f is the
        placeholder for the filename.
        """
        pass

    def guess_elf_loader(self):
        """Search for executables and try to read the ld.so pathname"""
        pass

    def get_original_loader(self):
        """Get the pathname of the original ld.so"""
        pass

    def get_container_loader(self):
        """Get an absolute pathname to the container ld.so"""
        pass

    def get_patch_last_path(self):
        """get last host pathname to the patched container"""
        pass

    def check_container_path(self):
        """verify if path to container is ok"""
        pass

    def get_patch_last_time(self):
        """get time in seconds of last full patch of container"""
        pass

    def patch_binaries(self):
        """Set all executables and libs to the ld.so absolute pathname"""
        pass

    def restore_binaries(self):
        """Restore all executables and libs to the original ld.so pathname"""
        pass

    def patch_ld(self, output_elf=None):
        """Patch ld.so"""
        pass

    def restore_ld(self):
        """Restore ld.so"""
        pass

    def _get_ld_config(self):
        """Get get directories from container ld.so.cache"""
        pass

    # pylint: disable=too-many-nested-blocks
    def _find_ld_libdirs(self, root_path=None):
        """search for library directories in container"""
        pass

    def get_ld_libdirs(self, force=False):
        """Get ld library paths"""
        pass

    def get_ld_library_path(self):
        """Get ld library paths"""
        pass
