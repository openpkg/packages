##
##  opus.spec -- OpenPKG RPM Package Specification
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

#   package information
Name:         opus
Summary:      Audio Codec Library
URL:          http://opus-codec.org/
Vendor:       J.M. Valin, K. Vos, T. Terriberry, K.V. Sorensen, S.S. Jensen, G. Maxwell
Packager:     OpenPKG Foundation e.V.
Distribution: OpenPKG Community
Class:        EVAL
Group:        Audio
License:      BSD
Version:      1.1.1
Release:      20151028

#   list of sources
Source0:      http://downloads.xiph.org/releases/opus/opus-%{version}-rc.tar.gz

#   build information
BuildPreReq:  OpenPKG, openpkg >= 20140101
PreReq:       OpenPKG, openpkg >= 20140101

%description
    Opus is a totally open, royalty-free, highly versatile audio codec.
    Opus is unmatched for interactive speech and music transmission
    over the Internet, but also intended for storage and streaming
    applications. It is standardized by the Internet Engineering Task
    Force (IETF) as RFC6716 which incorporated technology from Skype's
    SILK codec and Xiph.Org's CELT codec.

%track
    prog opus = {
        version   = %{version}
        url       = http://opus-codec.org/downloads/
        regex     = opus-(__VER__)\.tar\.gz
    }

%prep
    %setup -q -n opus-%{version}-rc

%build
    CC="%{l_cc}" \
    CFLAGS="%{l_cflags -O}" \
    %{l_bash} ./configure \
        --prefix=%{l_prefix} \
        --disable-shared
    %{l_make} %{l_mflags -O} \
        SHELL=%{l_bash}

%install
    %{l_make} %{l_mflags} install SHELL=%{l_bash} AM_MAKEFLAGS="DESTDIR=$RPM_BUILD_ROOT"
    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT %{l_files_std}

%files -f files

%clean

