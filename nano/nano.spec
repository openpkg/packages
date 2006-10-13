##
##  nano.spec -- OpenPKG RPM Package Specification
##  Copyright (c) 2000-2006 OpenPKG Foundation e.V. <http://openpkg.net/>
##  Copyright (c) 2000-2006 Ralf S. Engelschall <http://engelschall.com/>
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
%define       V_opkg   1.9.99p2
%define       V_dist   1.9.99pre2
%define       V_subdir 1.3

#   package information
Name:         nano
Summary:      GNU Clone of the PICO Text Editor
URL:          http://www.nano-editor.org/
Vendor:       Chris Allegretta
Packager:     OpenPKG Foundation e.V.
Distribution: OpenPKG Community
Class:        BASE
Group:        Editor
License:      GPL
Version:      %{V_opkg}
Release:      20061013

#   list of sources
Source0:      http://www.nano-editor.org/dist/v%{V_subdir}/nano-%{V_dist}.tar.gz
Patch0:       nano.patch

#   build information
Prefix:       %{l_prefix}
BuildRoot:    %{l_buildroot}
BuildPreReq:  OpenPKG, openpkg >= 20040130, make, pkgconfig
PreReq:       OpenPKG, openpkg >= 20040130
BuildPreReq:  slang >= 2.0.6-20060626
PreReq:       slang >= 2.0.6-20060626
AutoReq:      no
AutoReqProv:  no

%description
    NANO is a clone of the popular PICO text editor from the PINE mail
    package. It is a very small editor targeted for novice users.

%track
    prog nano = {
        version   = %{V_dist}
        url       = http://www.nano-editor.org/download.php
        regex     = nano-(\d+\.\d+.\d+(pre\d+)?)\s*\.tar\.gz
    }

%prep
    %setup -q -n nano-%{V_dist}
    %patch -p0

%build
    CC="%{l_cc}" \
    CFLAGS="%{l_cflags -O}" \
    CPPFLAGS="`pkg-config slang --cflags`" \
    LIBS="`pkg-config slang --libs`" \
    GREP="grep" \
    ./configure \
        --prefix=%{l_prefix} \
        --datarootdir=%{l_prefix} \
        --with-slang=%{l_prefix} \
        --enable-utf8 \
        --disable-nls
    %{l_make} %{l_mflags -O}

%install
    rm -rf $RPM_BUILD_ROOT
    %{l_make} %{l_mflags} install AM_MAKEFLAGS="DESTDIR=$RPM_BUILD_ROOT"
    strip $RPM_BUILD_ROOT%{l_prefix}/bin/nano >/dev/null 2>&1 || true
    rm -f $RPM_BUILD_ROOT%{l_prefix}/info/dir
    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT %{l_files_std}

%files -f files

%clean
    rm -rf $RPM_BUILD_ROOT

