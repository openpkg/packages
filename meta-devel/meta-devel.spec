##
##  meta-devel.spec -- OpenPKG RPM Specification
##  Copyright (c) 2000-2004 The OpenPKG Project <http://www.openpkg.org/>
##  Copyright (c) 2000-2004 Ralf S. Engelschall <rse@engelschall.com>
##  Copyright (c) 2000-2004 Cable & Wireless <http://www.cw.com/>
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
Name:         meta-devel
Summary:      OpenPKG Meta Package: Development Tools
URL:          -
Vendor:       The OpenPKG Project
Packager:     The OpenPKG Project
Distribution: OpenPKG
Class:        EVAL
Group:        Meta
License:      -
Version:      20040203
Release:      20040203

#   package options
%option       with_x11  no

#   build information
Prefix:       %{l_prefix}
BuildRoot:    %{l_buildroot}
BuildPreReq:  OpenPKG, openpkg >= 20040130
PreReq:       OpenPKG, openpkg >= 20040130
PreReq:       automake
PreReq:       autoconf
PreReq:       libtool
PreReq:       shtool
PreReq:       make
PreReq:       flex
PreReq:       bison
PreReq:       gcc
%if "%{with_x11}" == "yes"
PreReq:       ddd
%endif
AutoReq:      no
AutoReqProv:  no

%description
    This is the OpenPKG Meta Package for Development Tools. Installing
    this and its referenced packages ensures that all essential packages
    for developing in C/C++ are available on a particular platform.

    It references the following packages:
    automake, autoconf, libtool, shtool, make, flex, bison, gcc, gdb, ddd*

%track
    prog meta-devel = {
        disabled
        comment   = "this is a meta-package without any vendor sources"
        url       = http://www.openpkg.org/
        regex     = .*
    }

%prep

%build

%install

%files

%clean

