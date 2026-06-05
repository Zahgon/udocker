# -*- coding: utf-8 -*-
"""fakechroot execution engine"""

import os
import sys
import re
import subprocess

from udocker.genstr import is_genstr
from udocker.msg import Msg
from udocker.config import Config
from udocker.helper.osinfo import OSInfo
from udocker.helper.elfpatcher import ElfPatcher
from udocker.engine.base import ExecutionEngineCommon
from udocker.utils.fileutil import FileUtil
from udocker.utils.uvolume import Uvolume


class FakechrootEngine(ExecutionEngineCommon):
    """Docker container execution engine using Fakechroot
    Provides a chroot like environment to run containers.
    Uses Fakechroot as chroot alternative.
    Inherits from ContainerEngine class
    """

    def __init__(self, localrepo, exec_mode):
        super(FakechrootEngine, self).__init__(localrepo, exec_mode)
        self._fakechroot_so = ""
        self._elfpatcher = None
        self._recommend_expand_symlinks = False

    def select_fakechroot_so(self):
        """Select fakechroot sharable object library"""
        pass

    def _get_libc_pathname(self):
        """Get the pathname of libc in the container"""
        pass

    def _setup_container_user(self, user):
        """Override of _setup_container_user()"""
        pass

    def _uid_check(self):
        """Check the uid_map string for container run command"""
        pass

    def _get_volume_bindings(self):
        """Get the volume bindings string for fakechroot run"""
        pass

    def _get_access_filesok(self):
        """
        Circumvent mpi init issues when calling access()
        A list of certain existing files is provided
        """
        pass

    def _fakechroot_env_set(self):
        """fakechroot environment variables to set"""
        pass

    def _run_invalid_options(self):
        """check -p --publish -P --publish-all --net-coop"""
        pass

    def _run_add_script_support(self, exec_path):
        """Add an interpreter for non binary executables (scripts)"""
        pass

    def run(self, container_id):
        """Execute a Docker container using Fakechroot. This is the main
        method invoked to run the a container with Fakechroot.
          * argument: container_id or name
          * options:  many via self.opt see the help
        """
        pass
