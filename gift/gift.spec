##
##  gift.spec -- OpenPKG RPM Specification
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

#   package information
Name:         gift
Summary:      The giFT Internet File Sharing (Server Framework)
URL:          http://www.giftproject.org/
Vendor:       Josh Guilfoyle et al.
Packager:     The OpenPKG Project
Distribution: OpenPKG
Class:        PLUS
Group:        Network
License:      GPL
Version:      0.11.6
Release:      20040707

#   package options
%option       with_imagemagick  yes
%option       with_vorbis       yes

#   list of sources
Source0:      http://osdn.dl.sourceforge.net/gift/gift-%{version}.tar.bz2
Source1:      gift.sh
Patch0:       gift.patch

#   build information
Prefix:       %{l_prefix}
BuildRoot:    %{l_buildroot}
BuildPreReq:  OpenPKG, openpkg >= 20040130, libtool, make, gcc
PreReq:       OpenPKG, openpkg >= 20040130
BuildPreReq:  file
PreReq:       file
%if "%{with_imagemagick}" == "yes"
BuildPreReq:  imagemagick
PreReq:       imagemagick
%endif
%if "%{with_vorbis}" == "yes"
BuildPreReq:  vorbis-libs
PreReq:       vorbis-libs
%endif
AutoReq:      no
AutoReqProv:  no

%description
    giFT is an Internet File Sharing platform consisting of a server
    framework plus Peer-To-Peer (P2P) network backends to which giFT
    frontends can connect remotely.

    This package is the giFT Server Framework.

%track
    prog gift = {
        version   = %{version}
        url       = http://prdownloads.sourceforge.net/gift/
        regex     = gift-(__VER__)\.tar\.bz2
    }

%prep
    %setup -q
    %patch -p0

%build
    #   configure program
    CC="%{l_cc}" \
    CFLAGS="%{l_cflags -O}" \
    CPPFLAGS="%{l_cppflags}" \
    LDFLAGS="%{l_ldflags}" \
    LIBS="`. %{l_prefix}/lib/libltdl.la; echo $dependency_libs`" \
    ./configure \
        --prefix=%{l_prefix} \
        --enable-libmagic \
%if "%{with_imagemagick}" == "yes"
        --enable-imagemagick \
        --with-Magick=%{l_prefix} \
%else
        --disable-imagemagick \
%endif
%if "%{with_vorbis}" == "yes"
        --enable-libvorbis \
        --with-vorbis=%{l_prefix} \
%else
        --disable-libvorbis \
%endif
        --disable-shared

    #   build program
    %{l_make} %{l_mflags -O}

%install
    #   install program
    rm -rf $RPM_BUILD_ROOT
    %{l_make} %{l_mflags} install AM_MAKEFLAGS="DESTDIR=$RPM_BUILD_ROOT"

    #   post-adjust installation
    strip $RPM_BUILD_ROOT%{l_prefix}/bin/* >/dev/null 2>&1 || true

    #   install daemon control script
    %{l_shtool} install -c -m 755 %{l_value -s -a} \
        %{SOURCE gift.sh} $RPM_BUILD_ROOT%{l_prefix}/bin/gift

    #   determine installation files
    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT \
        %{l_files_std} \
        '%not %dir %{l_prefix}/lib/pkgconfig'

%files -f files

%clean
    rm -rf $RPM_BUILD_ROOT

