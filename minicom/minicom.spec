##
##  minicom.spec -- OpenPKG RPM Specification
##  Copyright (c) 2000-2002 Cable & Wireless Deutschland GmbH
##  Copyright (c) 2000-2002 Ralf S. Engelschall <rse@engelschall.com>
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
Name:         minicom
Summary:      Serial Line Terminal Program
URL:          http://www.netsonic.fi/~walker/minicom.html
Vendor:       Jukka Lahtinen
Packager:     The OpenPKG Project
Distribution: OpenPKG [EXP]
Group:        Communication
License:      BSD
Version:      1.83.1
Release:      20020529

#   list of sources
Source0:      http://www.netsonic.fi/~walker/minicom-%{version}.src.tar.gz
Patch0:       minicom.patch

#   build information
Prefix:       %{l_prefix}
BuildRoot:    %{l_buildroot}
BuildPreReq:  OpenPKG, openpkg >= 20020206, gettext, libiconv, lrzsz, make
PreReq:       OpenPKG, openpkg >= 20020206, lrzsz
AutoReq:      no
AutoReqProv:  no

%description
    Minicom is a terminal program for serial line communications.

%prep
    %setup -q
    %patch -p0

%build
    PATH="%{l_prefix}/bin:$PATH"
    export PATH
    %{l_shtool} subst \
        -e "s;/usr/bin/;%{l_prefix}/bin;g" \
        -e "s;/usr/local/bin/;%{l_prefix}/bin;g" \
        src/rwconf.c
    cd src
    %{l_make} %{l_mflags} \
        CC="%{l_cc}" \
        FLAGS="%{l_cflags -O} -I%{l_prefix}/include -D_SELECT -D_POSIX -D_DCDFLOW" \
        PROGS="minicom runscript ascii-xfr" \
        LFLAGS="-L%{l_prefix}/lib" \
        LIBS="-ltermcap -lintl -liconv" \
        BINDIR="%{l_prefix}/bin" \
        LIBDIR="%{l_prefix}/etc/minicom" \
        DOCDIR="%{l_prefix}/share/minicom" \
        MANDIR="%{l_prefix}/man/man1"

%install
    rm -rf $RPM_BUILD_ROOT
    PATH="%{l_prefix}/bin:$PATH"
    %{l_shtool} mkdir -f -p -m 755 \
        $RPM_BUILD_ROOT%{l_prefix}/bin \
        $RPM_BUILD_ROOT%{l_prefix}/man/man1 \
        $RPM_BUILD_ROOT%{l_prefix}/etc/minicom \
        $RPM_BUILD_ROOT%{l_prefix}/share/minicom
    for tool in minicom runscript ascii-xfr; do
        %{l_shtool} install -c -s -m 755 \
            src/$tool $RPM_BUILD_ROOT%{l_prefix}/bin/
        %{l_shtool} install -c -m 644 \
            man/$tool.1 $RPM_BUILD_ROOT%{l_prefix}/man/man1/
    done
    %{l_shtool} install -c -m 644 \
        src/minicom.users $RPM_BUILD_ROOT%{l_prefix}/etc/minicom/
    %{l_shtool} install -c -m 644 \
        src/minirc.dfl $RPM_BUILD_ROOT%{l_prefix}/etc/minicom/
    %{l_shtool} install -c -m 644 \
        tables/* $RPM_BUILD_ROOT%{l_prefix}/share/minicom/
    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT \
        %{l_files_std} \
        '%attr(4755,root,%{l_mgrp}) %{l_prefix}/bin/minicom'

%files -f files

%clean
    rm -rf $RPM_BUILD_ROOT

