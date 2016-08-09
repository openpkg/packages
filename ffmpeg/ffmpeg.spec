##
##  ffmpeg.spec -- OpenPKG RPM Package Specification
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
%define       V_tarball 3.1.2
%define       V_subdir  3.1.2

#   package information
Name:         ffmpeg
Summary:      Audio/Video Codec Toolkit
URL:          http://ffmpeg.org/
Vendor:       Various
Packager:     OpenPKG Foundation e.V.
Distribution: OpenPKG Community
Class:        PLUS
Group:        Video
License:      GPL/LGPL
Version:      %{V_tarball}
Release:      20160809

#   list of sources
Source0:      http://ffmpeg.org/releases/ffmpeg-%{V_tarball}.tar.bz2
Patch0:       ffmpeg.patch

#   build information
BuildPreReq:  OpenPKG, openpkg >= 20160101, perl, make, gcc, gcc::with_cxx = yes, yasm
PreReq:       OpenPKG, openpkg >= 20160101
BuildPreReq:  x264, openh264, x265, dirac, vorbis-libs, faac, lame, xvid, theora
PreReq:       x264, openh264, x265, dirac, vorbis-libs, faac, lame, xvid, theora
BuildPreReq:  libnut, gsm, zlib, bzip2, openjpeg, libvpx, opus, webp, tesseract
PreReq:       libnut, gsm, zlib, bzip2, openjpeg, libvpx, opus, webp, tesseract

%description
    FFmpeg is a toolkit of various audio and video codecs.

%track
    prog ffmpeg = {
        version   = %{V_tarball}
        url       = http://ffmpeg.org/download.html
        regex     = ffmpeg-(__VER__)\.tar\.bz2
    }

%prep
    %setup -q -n ffmpeg-%{V_subdir}
    %patch -p0

%build
    CC="%{l_cc}" \
    CXX="%{l_cxx}" \
    CFLAGS="%{l_cflags -O}" \
    CXXFLAGS="%{l_cxxflags -O}" \
    CPPFLAGS="%{l_cppflags}" \
    LDFLAGS="%{l_ldflags}" \
    ./configure \
        --cc="%{l_cc}" \
        --cxx="%{l_cxx}" \
        --ld="%{l_cc}" \
        --extra-cflags="%{l_cflags -O} %{l_cppflags}" \
        --extra-cxxflags="%{l_cxxflags -O} %{l_cppflags}" \
        --extra-ldflags="%{l_ldflags}" \
        --prefix=%{l_prefix} \
        --mandir=%{l_prefix}/man \
        --enable-gpl \
        --enable-nonfree \
        --enable-libvorbis \
        --enable-libopenh264 \
        --enable-libx264 \
        --enable-libx265 \
        --enable-libwebp \
        --enable-libvpx \
        --enable-libschroedinger \
        --enable-libfaac \
        --enable-libmp3lame \
        --enable-libxvid \
        --enable-libtheora \
        --enable-libopus \
        --enable-libgsm \
        --enable-libnut \
        --enable-libtesseract \
        --disable-libopenjpeg \
        --enable-bzlib \
        --enable-zlib \
        --disable-libspeex \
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

