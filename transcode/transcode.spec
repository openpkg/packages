##
##  transcode.spec -- OpenPKG RPM Package Specification
##  Copyright (c) 2000-2008 OpenPKG Foundation e.V. <http://openpkg.net/>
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
Name:         transcode
Summary:      Video Stream Transcoding
URL:          http://tcforge.berlios.de/
Vendor:       Thomas Oestreich et al.
Packager:     OpenPKG Foundation e.V.
Distribution: OpenPKG Community
Class:        EVAL
Group:        Video
License:      GPL
Version:      1.1.2
Release:      20090329

#   list of sources
Source0:      http://download.berlios.de/tcforge/transcode-%{version}.tar.bz2

#   build information
Prefix:       %{l_prefix}
BuildRoot:    %{l_buildroot}
BuildPreReq:  OpenPKG, openpkg >= 20060823
PreReq:       OpenPKG, openpkg >= 20060823
BuildPreReq:  ffmpeg, libdvdread, libmpeg2, xvid, x264, vorbis-libs, theora, faac, libxml, imagemagick, jpeg, libiconv
PreReq:       ffmpeg, libdvdread, libmpeg2, xvid, x264, vorbis-libs, theora, faac, libxml, imagemagick, jpeg, libiconv
AutoReq:      no
AutoReqProv:  no

%description
    Transcode is a command-line utility for Video stream processing.
    Decoding and encoding is done by loading modules that are
    responsible for feeding transcode with raw Video/Audio streams
    (import modules) and encoding the frames (export modules). It
    supports elementary Video and Audio frame transformations, including
    de-interlacing or fast resizing of video frames and loading of
    external filters.

%track
    prog transcode = {
        version   = %{version}
        url       = http://developer.berlios.de/project/showfiles.php?group_id=10094
        regex     = transcode-(__VER__)\.tar\.bz2
    }

%prep
    %setup -q

%build
    CC="%{l_cc}" \
    CFLAGS="%{l_cflags -O}" \
    CPPFLAGS="%{l_cppflags}" \
    LDFLAGS="%{l_ldflags}" \
    ./configure \
        --prefix=%{l_prefix} \
        --mandir=%{l_prefix}/man \
        --enable-ffmpeg \
        --enable-libavcodec \
        --with-libavcodec-prefix=%{l_prefix} \
        --enable-libavformat \
        --with-libavformat-prefix=%{l_prefix} \
        --enable-libdvdread \
        --with-libdvdread-prefix=%{l_prefix} \
        --enable-libmpeg2 \
        --with-libmpeg2-prefix=%{l_prefix} \
        --enable-xvid \
        --with-xvid-prefix=%{l_prefix} \
        --enable-x264 \
        --with-x264-prefix=%{l_prefix} \
        --enable-ogg \
        --with-ogg-prefix=%{l_prefix} \
        --enable-vorbis \
        --with-vorbis-prefix=%{l_prefix} \
        --enable-theora \
        --with-theora-prefix=%{l_prefix} \
        --enable-faac \
        --with-faac-prefix=%{l_prefix} \
        --enable-libxml2 \
        --with-libxml2-prefix=%{l_prefix} \
        --enable-imagemagick \
        --with-imagemagick-prefix=%{l_prefix} \
        --enable-libjpeg \
        --with-libjpeg-prefix=%{l_prefix} \
        --enable-iconv \
        --with-iconv-prefix=%{l_prefix} \
        --without-x

%install
    rm -rf $RPM_BUILD_ROOT
    %{l_make} %{l_mflags} install AM_MAKEFLAGS="DESTDIR=$RPM_BUILD_ROOT"
    strip $RPM_BUILD_ROOT%{l_prefix}/bin/* >/dev/null 2>&1 || true
    rm -rf $RPM_BUILD_ROOT%{l_prefix}/share/doc >/dev/null 2>&1 || true
    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT %{l_files_std}

%files -f files

%clean
    rm -rf $RPM_BUILD_ROOT

