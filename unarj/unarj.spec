##
##  unarj.spec -- OpenPKG RPM Specification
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

#   package version
%define       V_base  2.65
%define       V_diff  1

#   package information
Name:         unarj
Summary:      Unpacker for ARJ Format Files
URL:          http://www.arjsoft.com/arj.htm
Vendor:       ARJ Software
Packager:     The OpenPKG Project
Distribution: OpenPKG
Class:        PLUS
Group:        Archiver
License:      Open Source
Version:      %{V_base}
Release:      20040220

#   list of sources
Source0:      http://http.us.debian.org/debian/pool/non-free/u/unarj/unarj_%{V_base}.orig.tar.gz
Patch0:       http://http.us.debian.org/debian/pool/non-free/u/unarj/unarj_%{V_base}-%{V_diff}.diff.gz
Patch1:       unarj.patch

#   build information
Prefix:       %{l_prefix}
BuildRoot:    %{l_buildroot}
BuildPreReq:  OpenPKG, openpkg >= 20040130, gcc
PreReq:       OpenPKG, openpkg >= 20040130
AutoReq:      no
AutoReqProv:  no

%description
    UNARJ is an unpacking tool for ARJ format files.

%track
    prog unarj = {
        version   = %{version}
        url       = http://http.us.debian.org/debian/pool/non-free/u/unarj/
        regex     = unarj_(__VER__)\.orig\.tar\.gz
    }
    prog unarj:patch = {
        version   = %{version}-%{V_diff}
        url       = http://http.us.debian.org/debian/pool/non-free/u/unarj/
        regex     = unarj_(__VER__)\.diff\.gz
    }

%prep
    %setup -q
    %patch -p1 -P 0
    %patch -p0 -P 1

%build
    %{l_cc} %{l_cflags -O} -DUNIX -I. -o unarj unarj.c decode.c environ.c

%install
    rm -rf $RPM_BUILD_ROOT
    %{l_shtool} mkdir -f -p -m 755 \
        $RPM_BUILD_ROOT%{l_prefix}/bin \
        $RPM_BUILD_ROOT%{l_prefix}/man/man1
    %{l_shtool} install -c -s -m 755 \
        unarj $RPM_BUILD_ROOT%{l_prefix}/bin/
    %{l_shtool} install -c -m 644 \
        debian/unarj.man $RPM_BUILD_ROOT%{l_prefix}/man/man1/unarj.1
    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT %{l_files_std}

%files -f files

%clean
    rm -rf $RPM_BUILD_ROOT

