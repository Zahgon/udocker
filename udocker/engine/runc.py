# -*- coding: utf-8 -*-
"""runc execution engine"""

import sys
import os
import subprocess
import platform
import stat
import select
import json

from udocker.msg import Msg
from udocker.config import Config
from udocker.engine.base import ExecutionEngineCommon
from udocker.engine.proot import PRootEngine
from udocker.engine.nvidia import NvidiaMode
from udocker.helper.unique import Unique
from udocker.helper.hostinfo import HostInfo
from udocker.utils.fileutil import FileUtil
from udocker.utils.uvolume import Uvolume
from udocker.utils.filebind import FileBind


class RuncEngine(ExecutionEngineCommon):
    """Docker container execution engine using runc
    Provides a namespaces based user space container.
    Inherits from ContainerEngine class
    """

    def __init__(self, localrepo, exec_mode):
        super(RuncEngine, self).__init__(localrepo, exec_mode)
        self.executable = None                   # runc
        self._container_specjson = None
        self._container_specfile = None
        self._container_specdir = self.container_dir
        self._filebind = None
        self.execution_id = None
        self.engine_type = ""

    def select_runc(self):
        """Set runc executable and related variables"""
        pass

    def _load_spec(self, new=False):
        """Generate runc spec file"""
        pass

    def _save_spec(self):
        """Save spec file"""
        pass

    def _set_spec(self):
        """Set spec values"""
        pass

    def _set_id_mappings(self):
        """set uid and gid mappings"""
        pass

    def _del_namespace_spec(self, namespace):
        """Remove a namespace"""
        pass

    def _uid_check(self):
        """Check the uid_map string for container run command"""
        pass

    def _add_capabilities_spec(self):
        """Set the spec capabilities"""
        pass

    def _add_device_spec(self, dev_path, mode="rwm"):
        """Add device to the configuration"""
        pass

    def _add_devices(self):
        """Add devices to container"""
        pass

    def _add_mount_spec(self, host_source, cont_dest, rwmode=False,
                        fstype="none", options=None):
        """Add one mount point"""
        pass

    def _del_mount_spec(self, host_source, cont_dest):
        """Remove one mount point"""
        pass

    def _sel_mount_spec(self, host_source, cont_dest):
        """Select mount point"""
        pass

    def _mod_mount_spec(self, host_source, cont_dest, new):
        """Modify mount spec"""
        pass

    def _add_volume_bindings(self):
        """Get the volume bindings string for runc"""
        pass

    def _run_invalid_options(self):
        """check -p --publish -P --publish-all --net-coop"""
        pass

    def _proot_overlay(self, proot_mode="P2"):
        """Execute proot within runc"""
        pass

    def run(self, container_id):
        """Execute a Docker container using runc. This is the main method
        invoked to run the a container with runc.
          * argument: container_id or name
          * options:  many via self.opt see the help
        """
        pass

    def run_pty(self, cmd_l):
        """runc from a terminal"""
        pass

    def run_nopty(self, cmd_l):
        """runc without a terminal"""
        pass
