##
##  xdelta.spec -- OpenPKG RPM Package Specification
##  Copyright (c) 2000-2017 OpenPKG Foundation e.V. <http://openpkg.net/>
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
Name:         xdelta
Summary:      Binary Difference Tool
URL:          http://xdelta.org/
Vendor:       Joshua P. MacDonald
Packager:     OpenPKG Foundation e.V.
Distribution: OpenPKG Community
Class:        BASE
Group:        Patching
License:      GPL
Version:      3.0.0
Release:      20120713

#   list of sources
Source0:      http://xdelta.googlecode.com/files/xdelta%{version}.tar.gz

#   build information
BuildPreReq:  OpenPKG, openpkg >= 20160101, gcc, config
PreReq:       OpenPKG, openpkg >= 20160101
BuildPreReq:  zlib
PreReq:       zlib

%description
    Xdelta is a complete system for managing delta-compressed storage
    and network transport. Using the Xdelta system, you can easily
    incorporate this functionality into your application.

%track
    prog xdelta = {
        version   = %{version}
        url       = http://code.google.com/p/xdelta/downloads/list
        regex     = xdelta(3\.\d+[a-z])\.tar\.gz
    }

%prep
    %setup -q -n xdelta%{version}

%build
    %{l_shtool} subst \
        -e 's;gcc;%{l_cc};g' \
        Makefile
    %{l_make} %{l_mflags} \
        CC="%{l_cc}" \
        CFLAGS="%{l_cflags}" \
        xdelta3 xdelta3-all.o
    ar cr libxdelta3.a xdelta3-all.o
    ranlib libxdelta3.a

%install
    %{l_shtool} mkdir -f -p -m 755 \
        $RPM_BUILD_ROOT%{l_prefix}/bin \
        $RPM_BUILD_ROOT%{l_prefix}/man/man1 \
        $RPM_BUILD_ROOT%{l_prefix}/include \
        $RPM_BUILD_ROOT%{l_prefix}/lib
    %{l_shtool} install -c -s -m 755 \
        xdelta3 $RPM_BUILD_ROOT%{l_prefix}/bin/xdelta3
    %{l_shtool} install -c -m 644 \
        libxdelta3.a $RPM_BUILD_ROOT%{l_prefix}/lib/
    %{l_shtool} install -c -m 644 \
        xdelta3.h $RPM_BUILD_ROOT%{l_prefix}/include/
    %{l_shtool} install -c -m 644 \
        xdelta3.1 $RPM_BUILD_ROOT%{l_prefix}/man/man1/
    ln  $RPM_BUILD_ROOT%{l_prefix}/bin/xdelta3 \
        $RPM_BUILD_ROOT%{l_prefix}/bin/xdelta
    ln  $RPM_BUILD_ROOT%{l_prefix}/man/man1/xdelta3.1 \
        $RPM_BUILD_ROOT%{l_prefix}/man/man1/xdelta.1
    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT %{l_files_std}

%files -f files

%clean

