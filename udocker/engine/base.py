# -*- coding: utf-8 -*-
"""Superclass for the execution engines"""

import os
import sys
import re
import json

from udocker.genstr import is_genstr
from udocker.msg import Msg
from udocker.config import Config
from udocker.helper.nixauth import NixAuthentication
from udocker.helper.hostinfo import HostInfo
from udocker.helper.osinfo import OSInfo
from udocker.container.structure import ContainerStructure
from udocker.utils.filebind import FileBind
from udocker.utils.mountpoint import MountPoint
from udocker.utils.fileutil import FileUtil
from udocker.utils.uenv import Uenv
from udocker.utils.uvolume import Uvolume


class ExecutionEngineCommon(object):
    """Docker container execution engine parent class
    Provides the container execution methods that are common to
    the execution drivers.
    """

    # Metadata defaults
    opt = {}                     # Run options
    opt["nometa"] = False            # Don't load metadata
    opt["nosysdirs"] = False         # Bind host dirs
    opt["dri"] = False               # Directories needed for DRI
    opt["bindhome"] = False          # Bind user home dir
    opt["hostenv"] = False           # Pass host env
    opt["hostauth"] = False          # Use hostauth_list
    opt["containerauth"] = False     # Authentication from container
    opt["novol"] = []                # Volume bindings to ignore
    opt["env"] = Uenv()              # Environment from container
    opt["envfile"] = []              # File with environment variables
    opt["vol"] = []                  # Volumes to mount
    opt["cpuset"] = ""               # Container CPU affinity
    opt["user"] = ""                 # User to run in the container
    opt["cwd"] = ""                  # Default dir in the container
    opt["entryp"] = ""               # Container entrypoint
    opt["cmd"] = []                  # Command to execute
    opt["hostname"] = ""             # Hostname TBD
    opt["domain"] = ""               # Host domainname TBD
    opt["volfrom"] = []              # Mount vol from container TBD
    opt["portsmap"] = []             # Ports mapped in container
    opt["portsexp"] = []             # Ports exposed by container
    opt["devices"] = []              # Devices passed to container
    opt["nobanner"] = False          # Printing of startup banner

    def __init__(self, localrepo, exec_mode):
        self.localrepo = localrepo            # LocalRepository instance
        self.container_id = ""                # Container id
        self.container_dir = ""               # Container directory
        self.container_root = ""              # ROOT of container filesystem
        self.container_names = []             # Container names
        self.imagerepo = None                 # Imagerepo of container image
        self.hostauth_list = ()               # Authentication files to be used
        self.exec_mode = exec_mode            # ExecutionMode instance
        self.mountp = None                    # MountPoint object
        self.executable = ""                  # Executable proot, runc, etc

    def _has_option(self, search_option, arg=None):
        """Check if executable has a given cli option"""
        pass

    def _get_portsmap(self, by_container=True):
        """List of TCP/IP ports mapped indexed by container port"""
        pass

    def _check_exposed_ports(self):
        """TCP/UDP ports < 1024 in ExposedPorts JSON metadata
        The exposed ports format is  ExposedPorts:{ "80/tcp":{}, }
        """
        pass

    def _set_cpu_affinity(self):
        """Set the cpu affinity string for container run command"""
        pass

    def _create_mountpoint(self, host_path, cont_path, dirs_only=False):
        """Create mountpoint"""
        pass

    def _check_volumes(self):
        """Check volume paths"""
        pass

    def _get_bindhome(self):
        """Binding of the host $HOME in to the container $HOME"""
        pass

    def _is_volume(self, path):
        """Is path a host_path in the volumes list"""
        pass

    def _is_mountpoint(self, path):
        """Is path a host_path in the volumes list"""
        pass

    def _set_volume_bindings(self):
        """Set the volume bindings string for container run command"""
        pass

    def _check_paths(self):
        """Make sure we have a reasonable default PATH and CWD"""
        pass

    def _check_executable(self):
        """Check if executable exists and has execute permissions"""
        pass

    def _run_load_metadata(self, container_id):
        """Load container metadata from container JSON payload"""
        pass

    def _select_auth_files(self):
        """Select authentication files to use /etc/passwd /etc/group"""
        pass

    def _validate_user_str(self, user):
        """Parse string with uid:gid or username"""
        pass

    def _user_from_str(self, user, host_auth=None, container_auth=None):
        """user password entry from host or container passwd
           Returns (valid_user: bool, user_passwd_fields: dict)
        """
        pass

    def _setup_container_user(self, user):
        """Once we know which username to use inside the container
        we need to check if it exists in the passwd file that will
        be used inside the container. Since we can override the
        usage of the container /etc/passwd and /etc/group with
        files passed from the host, then we must check if this
        username is in the appropriate file so:
        1. check if the passwd will be the one of the host system
           either because we passwd --hostauth or because we did
           --volume=/etc/passwd:/etc/passwd
        2. else we are using the container original /etc/passwd
        In either case the user specified may not exist, in which
        case we copy the passwd file to a new file and we create
        the intended user. The file is then passwd/mapped into
        the container.
        """
        pass

    def _setup_container_user_noroot(self, user):
        """ Setup user for engines without root support.
        Equivalent to _setup_container_user() for engines without root support.
        """
        pass

    def _fill_user(self):
        """Fill in values for user to be used in the account creation.
        Provide default values in case the required fields are empty.
        """
        pass

    def _create_user(self, container_auth, host_auth):
        """If we need to create a new user then we first
        copy /etc/passwd and /etc/group to new files and them
        we add the user account into these copied files which
        later are binding/mapped/passed to the container. So
        setup this binding as well via hostauth.
        """
        pass

    def _run_banner(self, cmd, char="*"):
        """Print a container startup banner"""
        pass

    def _run_env_cleanup_dict(self):
        """Allow only to pass essential environment variables."""
        pass

    def _run_env_cleanup_list(self):
        """ Allow only to pass essential environment variables.
            Overriding parent ExecutionEngineCommon() class.
        """
        pass

    def _run_env_set(self):
        """Environment variables to set"""
        pass

    def _run_env_cmdoptions(self):
        """Load environment from file --env-file="""
        pass

    def _run_init(self, container_id):
        """Prepare execution of the container
        To be called by the run() method of the actual ExecutionEngine
        """
        pass

    def _get_saved_osenv(self, filename):
        """get saved osenv from json file"""
        pass

    def _is_same_osenv(self, filename):
        """Check if the host has changed"""
        pass

    def _save_osenv(self, filename, save=None):
        """Save host info for is_same_host()"""
        pass

    def _check_arch(self, fail=False):
        """Check if architecture is the same"""
        pass

    def _get_qemu(self, return_path=False):
        """Get the qemu binary name if emulation needed"""
        pass
