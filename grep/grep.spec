##
##  grep.spec -- OpenPKG RPM Specification
##  Copyright (c) 2000-2002 Cable & Wireless Deutschland GmbH
##  Copyright (c) 2000-2002 The OpenPKG Project <http://www.openpkg.org/>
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
Name:         grep
Summary:      Global Regular Expression Print
URL:          http://www.gnu.org/software/grep/
Vendor:       Free Software Foundation
Packager:     The OpenPKG Project
Distribution: OpenPKG [BASE]
Group:        Text
License:      GPL
Version:      2.5
Release:      20020823

#   list of sources
Source0:      ftp://ftp.gnu.org/gnu/grep/grep-%{version}.tar.gz

#   build information
Prefix:       %{l_prefix}
BuildRoot:    %{l_buildroot}
BuildPreReq:  OpenPKG, openpkg >= 20020206, libiconv, pcre, gcc, make, bison, gettext
PreReq:       OpenPKG, openpkg >= 20020206
AutoReq:      no
AutoReqProv:  no

%description
    Grep searches the named input FILEs (or standard input if no files are
    named, or the file name - is given) for lines containing a match to the
    given PATTERN. By default, grep prints the matching lines.

%prep
    %setup -q

%build
    CC="%{l_cc}" \
    CFLAGS="%{l_cflags -O}" \
    CPPFLAGS="-I%{l_prefix}/include" \
    LDFLAGS="-L%{l_prefix}/lib" \
    %{l_bash} ./configure \
        --prefix=%{l_prefix} \
        --with-included-gettext
    %{l_make} %{l_mflags -O}

%install
    rm -rf $RPM_BUILD_ROOT
    %{l_make} %{l_mflags} install \
        prefix=$RPM_BUILD_ROOT%{l_prefix} \
        exec_prefix=$RPM_BUILD_ROOT%{l_prefix}
    rm -f $RPM_BUILD_ROOT%{l_prefix}/info/dir
    rm -rf $RPM_BUILD_ROOT%{l_prefix}/share/locale
    strip $RPM_BUILD_ROOT%{l_prefix}/bin/* 2> /dev/null || true
    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT %{l_files_std}

%files -f files

%clean
    rm -rf $RPM_BUILD_ROOT

# FIXME: dv1 PMOD good line: source='error.c' object='error.o' libtool=no depfile='.deps/error.Po' tmpdepfile='.deps/error.TPo' depmode=gcc3 /cw/bin/bash ../depcomp /cw/bin/cc -DLIBDIR=\"/cw/lib\" -DHAVE_CONFIG_H -I. -I. -I.. -I.. -I. -I../intl  -I/cw/include  -O2 -pipe -I/cw/include -c `test -f error.c || echo './'`error.c
# FIXME: dv1 ROLL  bad line: source='error.c' object='error.o' libtool=no depfile='.deps/error.Po' tmpdepfile='.deps/error.TPo' depmode=gcc  /bin/sh      ../depcomp  cc        -DLIBDIR=\"/re/lib\" -DHAVE_CONFIG_H -I. -I. -I.. -I.. -I. -I../intl  -I/re/include  -O2 -pipe -I/re/include -c `test -f error.c || echo './'`error.c
# FIXME: both PMOD and ROLL show "checking whether strerror_r is declared... yes", but config.h is different
# FIXME: dv1:/tmp/thl/openpkg/grep-2.5/config.h                      #define HAVE_DECL_STRERROR_R 1
# FIXME: dv1:/ltmp/openpkg-dv1-ix86-freebsd4.6/TMP/grep-2.5/config.h #define HAVE_DECL_STRERROR_R 0
