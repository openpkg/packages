##
##  meta-core.spec -- OpenPKG RPM Specification
##  Copyright (c) 2000-2003 The OpenPKG Project <http://www.openpkg.org/>
##  Copyright (c) 2000-2003 Ralf S. Engelschall <rse@engelschall.com>
##  Copyright (c) 2000-2003 Cable & Wireless <http://www.cw.com/>
##
##  Permission to use, copy, modify, and distribute this software for
##  any purpose with or without fee is hereby granted, provided that
##  the above copyright notice and this permission notice appear in all
##  copies.
##
##  THIS SOFTWARE IS PROVIDED ``AS IS'' AND ANY EXPRESSED OR IMPLIED
##  WARRANTIES, INCLUDING, BUT NOT LIMITED TO, THE IMPLIED WARRANTIES OF
##  MERCHANTABILITY AND FITNESS FOR A PARTICULAR PURPOSE ARE DISCLAIMED.
##  IN NO EVENT SHALL THE AUTHORS AND COPYRIGHT HOLDERS AND THEIR
##  CONTRIBUTORS BE LIABLE FOR ANY DIRECT, INDIRECT, INCIDENTAL,
##  SPECIAL, EXEMPLARY, OR CONSEQUENTIAL DAMAGES (INCLUDING, BUT NOT
##  LIMITED TO, PROCUREMENT OF SUBSTITUTE GOODS OR SERVICES; LOSS OF
##  USE, DATA, OR PROFITS; OR BUSINESS INTERRUPTION) HOWEVER CAUSED AND
##  ON ANY THEORY OF LIABILITY, WHETHER IN CONTRACT, STRICT LIABILITY,
##  OR TORT (INCLUDING NEGLIGENCE OR OTHERWISE) ARISING IN ANY WAY OUT
##  OF THE USE OF THIS SOFTWARE, EVEN IF ADVISED OF THE POSSIBILITY OF
##  SUCH DAMAGE.
##

#   package information
Name:         meta-core
Summary:      OpenPKG Meta Package: CORE class packages
URL:          -
Vendor:       The OpenPKG Project
Packager:     The OpenPKG Project
Distribution: OpenPKG [EVAL]
Group:        Meta
License:      -
Version:      20030919
Release:      20030919

#   build information
Prefix:       %{l_prefix}
BuildRoot:    %{l_buildroot}
BuildPreReq:  OpenPKG, openpkg >= 20030103
PreReq:       OpenPKG, openpkg >= 20030103
PreReq:       autoconf
PreReq:       bash
PreReq:       binutils
PreReq:       bison
PreReq:       bzip2
PreReq:       cvs
PreReq:       flex
PreReq:       fsl
PreReq:       gcc
PreReq:       gzip
PreReq:       libtool
PreReq:       m4
PreReq:       make
PreReq:       ntp
PreReq:       openpkg
PreReq:       openssh
PreReq:       openssl
PreReq:       patch
PreReq:       perl
PreReq:       rsync
PreReq:       screen
PreReq:       shtool
PreReq:       tar
PreReq:       vim
PreReq:       zlib
AutoReq:      no
AutoReqProv:  no

%description
    This is the OpenPKG Meta Package for all CORE class packages.
    It references the following particular packages:

        autoconf, bash, binutils, bison, bzip2, cvs, flex, fsl, gcc,
        gzip, libtool, m4, make, ntp, openpkg, openssh, openssl, patch,
        perl, rsync, screen, shtool, tar, vim, zlib.

    Installing this and its referenced package allows you to make sure
    that all CORE class packages can be built on a particular platform.
    Additionally, the CORE class packages provide a reasonable set of
    base packages mostly all machines should have installed.

%prep

%build

%install

%files

%clean

