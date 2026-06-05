# -*- coding: utf-8 -*-
"""Singularity execution engine"""

import sys
import os
import subprocess

from udocker.engine.base import ExecutionEngineCommon
from udocker.msg import Msg
from udocker.config import Config
from udocker.helper.nixauth import NixAuthentication
from udocker.helper.unique import Unique
from udocker.helper.hostinfo import HostInfo
from udocker.utils.fileutil import FileUtil
from udocker.utils.uvolume import Uvolume
from udocker.utils.filebind import FileBind


class SingularityEngine(ExecutionEngineCommon):
    """Docker container execution engine using singularity
    Provides a namespaces based user space container.
    Inherits from ContainerEngine class
    """

    def __init__(self, localrepo, exec_mode):
        super(SingularityEngine, self).__init__(localrepo, exec_mode)
        self.executable = None                   # singularity
        self.execution_id = None

    def select_singularity(self):
        """Set singularity executable and related variables"""
        pass

    def _get_volume_bindings(self):
        """Get the volume bindings string for singularity exec"""
        pass

    def _singularity_env_get(self):
        """Build environment string with user specified environment in
        the form SINGULARITYENV_var=value
        """
        pass

    def _make_container_directories(self):
        """Create directories expected by Singularity"""
        pass

    def _run_invalid_options(self):
        """check -p --publish -P --publish-all --net-coop"""
        pass

    def _run_as_root(self):
        """Set configure running as normal user or as root via --fakeroot
        """
        pass

    def run(self, container_id):
        """Execute a Docker container using singularity.
        This is the main method invoked to run a container with singularity.
          * argument: container_id or name
          * options:  many via self.opt see the help
        """
        pass
