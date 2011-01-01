##
##  libnetdude.spec -- OpenPKG RPM Package Specification
##  Copyright (c) 2000-2011 OpenPKG Foundation e.V. <http://openpkg.net/>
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
Name:         libnetdude
Summary:      NetDude Library
URL:          http://netdude.sourceforge.net/
Vendor:       Christian Kreibich
Packager:     OpenPKG Foundation e.V.
Distribution: OpenPKG Community
Class:        EVAL
Group:        Capturing
License:      MIT-style
Version:      0.12
Release:      20100317

#   list of sources
Source0:      http://switch.dl.sourceforge.net/netdude/libnetdude-%{version}.tar.gz
Patch0:       libnetdude.patch

#   build information
BuildPreReq:  OpenPKG, openpkg >= 20100101, libpcap, libpcapnav >= 0.5, glib, tcpdump
PreReq:       OpenPKG, openpkg >= 20100101, libpcap, libpcapnav >= 0.5, glib, tcpdump

%description
    This is the networking backend library of NetDude. It performs the
    packet analyzing and manipulations.

%track
    prog libnetdude = {
        version   = %{version}
        url       = http://sourceforge.net/projects/netdude/files/
        regex     = libnetdude-(__VER__)\.tar\.gz
    }

%prep
    %setup -q
    %patch -p0
    cp %{l_shtool} .

%build
    CC="%{l_cc}" \
    CFLAGS="%{l_cflags -O}" \
    CPPFLAGS="%{l_cppflags}" \
    LDFLAGS="%{l_ldflags}" \
    ./configure \
        --prefix=%{l_prefix} \
        --with-pcapnav-prefix=%{l_prefix} \
        --with-glib-prefix=%{l_prefix} \
        --with-tcpdump=%{l_prefix}/bin/tcpdump \
        --disable-gtk-doc
    %{l_make} %{l_mflags -O}

%install
    %{l_make} %{l_mflags} install AM_MAKEFLAGS="DESTDIR=$RPM_BUILD_ROOT"
    rm -rf $RPM_BUILD_ROOT%{l_prefix}/share/gtk-doc
    rm -f $RPM_BUILD_ROOT%{l_prefix}/lib/libnetdude.so*
    rm -f $RPM_BUILD_ROOT%{l_prefix}/lib/libnetdude.la
    strip $RPM_BUILD_ROOT%{l_prefix}/bin/* >/dev/null 2>&1 || true
    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT %{l_files_std}

%files -f files

%clean

