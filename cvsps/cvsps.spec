##
##  cvsps.spec -- OpenPKG RPM Specification
##  Copyright (c) 2000-2005 The OpenPKG Project <http://www.openpkg.org/>
##  Copyright (c) 2000-2005 Ralf S. Engelschall <rse@engelschall.com>
##  Copyright (c) 2000-2005 Cable & Wireless <http://www.cw.com/>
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
Name:         cvsps
Summary:      CVS Patchset Utility
URL:          http://www.cobite.com/cvsps/
Vendor:       David Mansfield
Packager:     The OpenPKG Project
Distribution: OpenPKG
Class:        EVAL
Group:        SCM
License:      GPL
Version:      2.0rc1
Release:      20040207

#   list of sources
Source0:      http://www.cobite.com/cvsps/cvsps-%{version}.tar.gz
Patch0:       cvsps.patch

#   build information
Prefix:       %{l_prefix}
BuildRoot:    %{l_buildroot}
BuildPreReq:  OpenPKG, openpkg >= 20040130, gcc, zlib
PreReq:       OpenPKG, openpkg >= 20040130, zlib
AutoReq:      no
AutoReqProv:  no

%description
    CVSps is a program for generating "patchset" information from a CVS
    repository. A patchset in this case is defined as a set of changes
    made to a collection of files, and all committed at the same time
    (using a single "cvs commit" command). This information is valuable
    to seeing the big picture of the evolution of a CVS project. While
    CVS tracks revision information, it is often difficult to see what
    changes were committed "atomically" to the repository.

%track
    prog cvsps = {
        version   = %{version}
        url       = http://www.cobite.com/cvsps/
        regex     = cvsps-(__VER__)\.tar\.gz
    }

%prep
    %setup -q
    %patch -p0

%build
    extra_libs=""
    case "%{l_platform -t}" in
        *-sunos* ) extra_libs="-lsocket -lnsl" ;;
    esac
    %{l_make} %{l_mflags -O} \
        CC="%{l_cc} %{l_cppflags}" LDFLAGS="%{l_ldflags} ${extra_libs}"

%install
    rm -rf $RPM_BUILD_ROOT
    %{l_shtool} mkdir -f -p -m 755 \
        $RPM_BUILD_ROOT%{l_prefix}/bin \
        $RPM_BUILD_ROOT%{l_prefix}/man/man1
    %{l_shtool} install -c -s -m 755 \
        cvsps $RPM_BUILD_ROOT%{l_prefix}/bin/
    %{l_shtool} install -c -m 644 \
        cvsps.1 $RPM_BUILD_ROOT%{l_prefix}/man/man1/
    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT %{l_files_std}

%files -f files

%clean
    rm -rf $RPM_BUILD_ROOT

