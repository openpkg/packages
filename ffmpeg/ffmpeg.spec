##
##  ffmpeg.spec -- OpenPKG RPM Package Specification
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

#   package version
%define       V_tarball 20100604
%define       V_subdir  2010-06-04

#   package information
Name:         ffmpeg
Summary:      Audio/Video Codec Toolkit
URL:          http://ffmpeg.org/
Vendor:       Various
Packager:     OpenPKG Foundation e.V.
Distribution: OpenPKG Community
Class:        EVAL
Group:        Video
License:      GPL/LGPL
Version:      %{V_tarball}
Release:      20100605

#   package options
%option       with_vp8   no

#   list of sources
Source0:      http://download.openpkg.org/components/versioned/ffmpeg/ffmpeg-export-snapshot-%{V_tarball}.tar.bz2
Patch0:       ffmpeg.patch

#   build information
BuildPreReq:  OpenPKG, openpkg >= 20100101, perl, make, gcc
PreReq:       OpenPKG, openpkg >= 20100101
BuildPreReq:  x264, dirac, speex, vorbis-libs, faac, faad, lame, xvid, theora, libnut, gsm, zlib, bzip2, openjpeg, libvpx
PreReq:       x264, dirac, speex, vorbis-libs, faac, faad, lame, xvid, theora, libnut, gsm, zlib, bzip2, openjpeg, libvpx
%if "%{with_vp8}" == "yes"
BuildPreReq:  libvpx
PreReq:       libvpx
%endif

%description
    FFmpeg is a toolkit of various audio and video codecs.

%track
    prog ffmpeg = {
        version   = %{V_tarball}
        url       = http://download.openpkg.org/components/versioned/ffmpeg/
        regex     = ffmpeg-export-snapshot-(__VER__)\.tar\.bz2
    }

%prep
    %setup -q -n ffmpeg-export-%{V_subdir}
    %patch -p0

%build
    CC="%{l_cc}" \
    CFLAGS="%{l_cflags -O}" \
    CPPFLAGS="%{l_cppflags}" \
    LDFLAGS="%{l_ldflags}" \
    ./configure \
        --extra-cflags="%{l_cflags -O} %{l_cppflags}" \
        --extra-ldflags="%{l_ldflags}" \
        --prefix=%{l_prefix} \
        --mandir=%{l_prefix}/man \
        --enable-gpl \
        --enable-nonfree \
        --enable-libspeex \
        --enable-libvorbis \
        --enable-libx264 \
%if "%{with_vp8}" == "yes"
        --enable-libvpx \
%endif
        --enable-libschroedinger \
        --disable-libdirac \
        --enable-libfaac \
        --enable-libfaad \
        --enable-libmp3lame \
        --enable-libxvid \
        --enable-libtheora \
        --enable-libgsm \
        --enable-libnut \
        --enable-libopenjpeg \
        --enable-bzlib \
        --enable-zlib \
        --disable-protocol=udp \
        --disable-devices \
        --disable-shared
    %{l_make} %{l_mflags} M=""

%install
    %{l_make} %{l_mflags} install DESTDIR=$RPM_BUILD_ROOT
    strip $RPM_BUILD_ROOT%{l_prefix}/bin/* >/dev/null 2>&1 || true
    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT %{l_files_std}

%files -f files

%clean

