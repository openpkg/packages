##
##  imap.spec -- OpenPKG RPM Specification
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

#   package version
%define       V_real 2004.RC9
%define       V_here 2004rc9

#   package information
Name:         imap
Summary:      The IMAP Library
URL:          http://www.washington.edu/imap/
Vendor:       University of Washington
Packager:     The OpenPKG Project
Distribution: OpenPKG
Class:        BASE
Group:        Mail
License:      University of Washington's Free-Fork License
Version:      %{V_here}
Release:      20040428

#   list of sources
Source0:      ftp://ftp.cac.washington.edu/imap/imap-%{V_real}.tar.Z

#   build information
Prefix:       %{l_prefix}
BuildRoot:    %{l_buildroot}
BuildPreReq:  OpenPKG, openpkg >= 20040130, openssl, gcc
PreReq:       OpenPKG, openpkg >= 20040130, openssl
AutoReq:      no
AutoReqProv:  no

%description
    The IMAP library provides a C API for IMAP client access.

%track
    prog imap = {
        version   = %{V_real}
        url       = ftp://ftp.cac.washington.edu/imap/
        regex     = imap-(__VER__)\.tar\.Z
    }

%prep
    %setup -q -n imap-%{V_real}

%build
    os=""
    case "%{l_platform -t}" in
        *-freebsd* ) os=bsf ;;
        *-linux*   ) os=slx ;;
        *-sunos*   ) os=gso ;;
        *-irix*    ) os=gsg ;;
        *) echo "Unsupported platform %{l_platform -t}" 1>&2; exit 1 ;;
    esac
    %{l_make} $os \
        SSLDIR=%{l_prefix} \
        EXTRACFLAGS='%{l_cppflags openssl}' \
        EXTRALDFLAGS='%{l_ldflags}'

%install
    rm -rf $RPM_BUILD_ROOT
    %{l_shtool} mkdir -f -p -m 755 \
        $RPM_BUILD_ROOT%{l_prefix}/include/imap \
        $RPM_BUILD_ROOT%{l_prefix}/lib
    %{l_shtool} install -c -m 644 \
        c-client/*.h \
        c-client/linkage.c \
        $RPM_BUILD_ROOT%{l_prefix}/include/imap/
    rm -f $RPM_BUILD_ROOT%{l_prefix}/include/imap/os_*.h
    %{l_shtool} install -c -m 644 c-client/c-client.a \
        $RPM_BUILD_ROOT%{l_prefix}/lib/libimap.a
    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT %{l_files_std}

%files -f files

%clean
    rm -rf $RPM_BUILD_ROOT

