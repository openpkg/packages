##
##  iftop.spec -- OpenPKG RPM Package Specification
##  Copyright (c) 2000-2007 OpenPKG Foundation e.V. <http://openpkg.net/>
##  Copyright (c) 2000-2007 Ralf S. Engelschall <http://engelschall.com/>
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
Name:         iftop
Summary:      Display Network Interface Activity
URL:          http://www.ex-parrot.com/~pdw/iftop
Vendor:       Paul Warren & Chris Lightfoot
Packager:     OpenPKG Foundation e.V.
Distribution: OpenPKG Community
Class:        EVAL
Group:        Capturing
License:      GPL
Version:      0.17
Release:      20061013

#   list of sources
Source0:      http://www.ex-parrot.com/~pdw/iftop/download/iftop-%{version}.tar.gz
Patch0:       iftop.patch

#   build information
Prefix:       %{l_prefix}
BuildRoot:    %{l_buildroot}
BuildPreReq:  OpenPKG, openpkg >= 20040130
PreReq:       OpenPKG, openpkg >= 20040130
BuildPreReq:  libpcap, ncurses
PreReq:       libpcap, ncurses
AutoReq:      no
AutoReqProv:  no

%description
    iftop does for network usage what top(1) does for CPU usage. It
    listens to network traffic on a named interface and displays a table
    of current bandwidth usage by pairs of hosts.

%track
    prog iftop = {
        version   = %{version}
        url       = http://www.ex-parrot.com/~pdw/iftop/download/
        regex     = iftop-(__VER__)\.tar\.gz
    }

%prep
    %setup -q
    %patch -p0

%build
    cf=""
    lf=""
    case "%{l_platform -t}" in
        *-freebsd*) pf=freebsd; cf="-pthread"; lf="" ;;
        *-linux*)   pf=linux;   cf="-pthread"; lf="" ;;
        *-hpux*)    pf=hp-11;   cf="-pthread"; lf="" ;;
        *-sunos*)   pf=solaris; cf="%{l_cppflags ncurses}"; lf="-lpthread" ;;
        *-aix*)     pf=aix;     cf="-pthread"; lf="" ;;
    esac
    CC="%{l_cc}" \
    CFLAGS="%{l_cflags -O} $cf" \
    CPPFLAGS="%{l_cppflags}" \
    LDFLAGS="%{l_ldflags} $lf" \
    ./configure \
        --prefix=%{l_prefix}
    %{l_make} %{l_mflags -O}

%install
    rm -rf $RPM_BUILD_ROOT
    %{l_make} %{l_mflags} install AM_MAKEFLAGS="DESTDIR=$RPM_BUILD_ROOT"
    strip $RPM_BUILD_ROOT%{l_prefix}/sbin/* >/dev/null 2>&1 || true
    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT %{l_files_std}

%files -f files

%clean
    rm -rf $RPM_BUILD_ROOT

