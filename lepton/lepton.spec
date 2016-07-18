##
##  lepton.spec -- OpenPKG RPM Package Specification
##  Copyright (c) 2000-2016 OpenPKG Foundation e.V. <http://openpkg.net/>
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
%define       V_opkg 1.2.1
%define       V_snap 20160718

#   package information
Name:         lepton
Summary:      JPEG Image Optimization Tool
URL:          https://github.com/dropbox/lepton
Vendor:       Dropbox
Packager:     OpenPKG Foundation e.V.
Distribution: OpenPKG Community
Class:        EVAL
Group:        Graphics
License:      Apache
Version:      %{V_opkg}
Release:      20160718

#   list of sources
Source0:      https://github.com/dropbox/lepton/archive/%{version}.tar.gz
Patch0:       lepton.patch

#   build information
BuildPreReq:  OpenPKG, openpkg >= 20160101, automake, autoconf
PreReq:       OpenPKG, openpkg >= 20160101

%description
    Lepton is a tool and file format for losslessly compressing JPEGs
    by an average of 22%. This can be used to archive large photo
    collections, or to serve images live and save 22% bandwith.

%track
    prog lepton = {
        version   = %{version}
        url       = https://github.com/dropbox/lepton/releases
        regex     = (__VER__)\.tar\.gz
    }

%prep
    %setup -q
    %patch -p0

%build
    %{l_shtool} subst \
        -e 's;BSD;__FreeBSD__;' \
        src/io/DecoderPlatform.hh \
        src/io/seccomp-bpf.hh \
        src/lepton/fork_serve.cc \
        src/lepton/jpgcoder.cc \
        src/lepton/socket_serve.cc \
        src/vp8/model/jpeg_meta.hh \
        src/vp8/util/vpx_config.hh
    autoreconf -fi
    CC="%{l_cc}" \
    CXX="%{l_cxx}" \
    CFLAGS="%{l_cflags -O}" \
    CXXFLAGS="%{l_cxxflags -O}" \
    CPPFLAGS="%{l_cppflags}" \
    LDFLAGS="%{l_ldflags}" \
    ./configure \
        --prefix=%{l_prefix}
    %{l_make} %{l_mflags -O}

%install
    %{l_make} %{l_mflags} install AM_MAKEFLAGS="DESTDIR=$RPM_BUILD_ROOT"
    strip $RPM_BUILD_ROOT%{l_prefix}/bin/* >/dev/null 2>&1 || true
    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT %{l_files_std}

%files -f files

%clean

