##
##  ttyrec.spec -- OpenPKG RPM Package Specification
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
Name:         ttyrec
Summary:      Terminal Recording Utilities
URL:          http://0xcc.net/ttyrec/
Vendor:       Satoru Takabayashi
Packager:     OpenPKG Foundation e.V.
Distribution: OpenPKG Community
Class:        EVAL
Group:        Terminal
License:      BSD
Version:      1.0.8
Release:      20120725

#   list of sources
Source0:      http://0xcc.net/ttyrec/ttyrec-%{version}.tar.gz
Patch0:       ttyrec.patch

#   build information
BuildPreReq:  OpenPKG, openpkg >= 20160101
PreReq:       OpenPKG, openpkg >= 20160101

%description
    Ttyrec is a tty recorder. Recorded data can be played back with the
    included ttyplay command. ttyrec is just a derivative of script
    command for recording timing information with microsecond accuracy
    as well. It can record emacs -nw, vi, lynx, or any programs running
    on tty.

%track
    prog ttyrec = {
        version   = %{version}
        url       = http://0xcc.net/ttyrec/
        regex     = ttyrec-(__VER__)\.tar\.gz
    }

%prep
    %setup -q
    %patch -p0

%build
    CC="%{l_cc}"
    CFLAGS="%{l_cflags -O}"
    LDFLAGS="%{l_ldflags}"
    LIBS=""
    case "%{l_platform -t}" in
        *-sunos*   ) CFLAGS="$CFLAGS -DSVR4" ;;
        *-linux*   ) CFLAGS="$CFLAGS -DHAVE_getpt" ;;
        *-freebsd* ) CFLAGS="$CFLAGS -DHAVE_openpty"; LIBS="$LIBS -lutil" ;;
    esac
    %{l_make} %{l_mflags} \
        CC="$CC" \
        CFLAGS="$CFLAGS" \
        LDFLAGS="$LDFLAGS" \
        LIBS="$LIBS"

%install
    %{l_shtool} mkdir -f -p -m 755 \
        $RPM_BUILD_ROOT%{l_prefix}/bin \
        $RPM_BUILD_ROOT%{l_prefix}/man/man1
    %{l_shtool} install -c -s -m 755 \
        ttyrec ttyplay ttytime \
        $RPM_BUILD_ROOT%{l_prefix}/bin/
    %{l_shtool} install -c -m 644 \
        ttyrec.1 ttyplay.1 ttytime.1 \
        $RPM_BUILD_ROOT%{l_prefix}/man/man1/
    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT %{l_files_std}

%files -f files

%clean

