##
##  mplayer.spec -- OpenPKG RPM Package Specification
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

#   package versions
%define       V_mplayer          1.0pre8
%define       V_codecs_essential 20061022
%define       V_codecs_quicktime 20040704
%define       V_skin_blue        1.7
%define       V_skin_dvdplayer   1.1
%define       V_skin_industrial  1.0
%define       V_skin_osxbrushed  2.3
%define       V_skin_orange      1.3
%define       V_skin_powerplayer 1.1
%define       V_skin_proton      1.2
%define       V_extension_live   2007.08.03a

#   package information
Name:         mplayer
Summary:      Multimedia Player
URL:          http://www.mplayerhq.hu/
Vendor:       Árpád Gereöffy et al.
Packager:     OpenPKG Foundation e.V.
Distribution: OpenPKG Community
Class:        EVAL
Group:        Video
License:      GPL and others
Version:      %{V_mplayer}
Release:      20070807

#   build options
%option       with_gui    yes
%option       with_win32  yes

#   list of sources
Source0:      ftp://ftp2.mplayerhq.hu/MPlayer/releases/MPlayer-%{V_mplayer}.tar.bz2
Source1:      ftp://ftp2.mplayerhq.hu/MPlayer/releases/codecs/windows-essential-%{V_codecs_essential}.zip
Source2:      ftp://ftp2.mplayerhq.hu/MPlayer/releases/fonts/font-arial-iso-8859-1.tar.bz2
Source3:      ftp://ftp2.mplayerhq.hu/MPlayer/Skin/Blue-%{V_skin_blue}.tar.bz2
Source4:      ftp://ftp2.mplayerhq.hu/MPlayer/Skin/DVDPlayer-%{V_skin_dvdplayer}.tar.bz2
Source5:      ftp://ftp2.mplayerhq.hu/MPlayer/Skin/Industrial-%{V_skin_industrial}.tar.bz2
Source6:      ftp://ftp2.mplayerhq.hu/MPlayer/Skin/OSX-Brushed-%{V_skin_osxbrushed}.tar.bz2
Source7:      ftp://ftp2.mplayerhq.hu/MPlayer/Skin/Orange-%{V_skin_orange}.tar.bz2
Source8:      ftp://ftp2.mplayerhq.hu/MPlayer/Skin/PowerPlayer-%{V_skin_powerplayer}.tar.bz2
Source9:      ftp://ftp2.mplayerhq.hu/MPlayer/Skin/proton-%{V_skin_proton}.tar.bz2
Source10:     http://www.live555.com/liveMedia/public/live.%{V_extension_live}.tar.gz
Patch0:       mplayer.patch

#   build information
Prefix:       %{l_prefix}
BuildRoot:    %{l_buildroot}
BuildPreReq:  OpenPKG, openpkg >= 20040130, X11, gcc3, make, sed
PreReq:       OpenPKG, openpkg >= 20040130, X11
BuildPreReq:  zlib, libiconv, sdl, freetype, jpeg, png
PreReq:       zlib, libiconv, sdl, freetype, jpeg, png
BuildPreReq:  lame, vorbis-libs, lzo, libsmbclient, aalib
PreReq:       lame, vorbis-libs, lzo, libsmbclient, aalib
%if "%{with_gui}" == "yes"
BuildPreReq:  glib, gtk
PreReq:       glib, gtk
%endif
AutoReq:      no
AutoReqProv:  no

%description
    This is the Unix movie player. MPlayer can play most standard
    video formats out of the box and almost all others with the help
    of external codecs. MPlayer works best from the command line, but
    visual feedback for many functions is available from its onscreen
    status display (OSD), which is also used for displaying subtitles.

%track
    prog mplayer = {
        version   = %{V_mplayer}
        url       = ftp://ftp2.mplayerhq.hu/MPlayer/releases/
        regex     = MPlayer-(__VER__)\.tar\.bz2
    }
    prog mplayer:codecs_essential = {
        version   = %{V_codecs_essential}
        url       = ftp://ftp2.mplayerhq.hu/MPlayer/releases/codecs/
        regex     = windows-essential-(__VER__)\.zip
    }
    prog mplayer:skin_blue = {
        version   = %{V_skin_blue}
        url       = ftp://ftp2.mplayerhq.hu/MPlayer/Skin/
        regex     = Blue-(__VER__)\.tar\.bz2
    }
    prog mplayer:skin_dvdplayer = {
        version   = %{V_skin_dvdplayer}
        url       = ftp://ftp2.mplayerhq.hu/MPlayer/Skin/
        regex     = DVDPlayer-(__VER__)\.tar\.bz2
    }
    prog mplayer:skin_industrial = {
        version   = %{V_skin_industrial}
        url       = ftp://ftp2.mplayerhq.hu/MPlayer/Skin/
        regex     = Industrial-(__VER__)\.tar\.bz2
    }
    prog mplayer:skin_osxbrushed = {
        version   = %{V_skin_osxbrushed}
        url       = ftp://ftp2.mplayerhq.hu/MPlayer/Skin/
        regex     = OSX-Brushed-(__VER__)\.tar\.bz2
    }
    prog mplayer:skin_orange = {
        version   = %{V_skin_orange}
        url       = ftp://ftp2.mplayerhq.hu/MPlayer/Skin/
        regex     = Orange-(__VER__)\.tar\.bz2
    }
    prog mplayer:skin_powerplayer = {
        version   = %{V_skin_powerplayer}
        url       = ftp://ftp2.mplayerhq.hu/MPlayer/Skin/
        regex     = PowerPlayer-(__VER__)\.tar\.bz2
    }
    prog mplayer:skin_proton = {
        version   = %{V_skin_proton}
        url       = ftp://ftp2.mplayerhq.hu/MPlayer/Skin/
        regex     = proton-(__VER__)\.tar\.bz2
    }
    prog mplayer:extension_live = {
        version   = %{V_extension_live}
        url       = http://www.live555.com/liveMedia/public/
        regex     = live\.(200\d\.\d+\.\d+[a-z]?)\.tar\.gz
    }

%prep
    %setup -q -n MPlayer-%{V_mplayer}
    %setup -q -n MPlayer-%{V_mplayer} -T -D -a 10
    %patch -p0
    %{l_shtool} subst \
        -e 's; *-I/usr/local/include/*[a-zA-Z0-9{},/ ]*;;g' \
        -e 's; */usr/local/include/*[a-zA-Z0-9{},/ ]*;;g' \
        -e 's; *-L/usr/local/lib/*[a-zA-Z0-9{},/ ]*;;g' \
        -e 's; */usr/local/lib/*[a-zA-Z0-9{},/ ]*;;g' \
        -e 's; */usr/local/*[a-zA-Z0-9{},/ ]*;;g' \
        configure
    %{l_shtool} subst \
        -e 's;u_int\([0-9]*\)_t;uint\1_t;g' \
        drivers/radeon/radeonfb.c \
        loader/module.c \
        loader/wrapper.h \
        libmpdvdkit2/bsdi_ioctl.c \
        libdha/sysdep/AsmMacros_alpha.h \
        live/groupsock/*.cpp \
        live/groupsock/include/*.h \
        live/groupsock/include/*.hh \
        live/liveMedia/*.cpp \
        live/liveMedia/*.hh \
        live/liveMedia/include/*.hh

%build
    #   translate target names into qmake system types
    case "%{l_platform -t}" in
        *-sunos*   ) host=solaris ;;
        *-linux*   ) host=linux   ;;
        *-freebsd* ) host=freebsd ;;
        *          ) host=`uname | tr A-Z a-z` ;;
    esac

    #   build live streaming libs first
    ( cd live
      ./genMakefiles $host
      %{l_make} %{l_mflags}
    ) || exit $?

    #   configure programs
    CC="%{l_prefix}/bin/gcc3" \
    CXX="%{l_prefix}/bin/g++3" \
    CFLAGS="%{l_cflags -O}" \
    CXXFLAGS="%{l_cxxflags -O} -Wno-deprecated" \
    CPPFLAGS="%{l_cppflags lzo .}" \
    LDFLAGS="%{l_ldflags}" \
    _ld_aa=`%{l_prefix}/bin/aalib-config --libs` \
    ./configure </dev/null \
        --prefix=%{l_prefix} \
        --confdir=%{l_prefix}/etc/mplayer/ \
        --with-codecsdir=%{l_prefix}/libexec/mplayer/codecs/ \
%if "%{with_gui}" == "yes"
        --enable-gui \
        --with-glib-config=%{l_prefix}/bin/glib-config \
        --with-gtk-config=%{l_prefix}/bin/gtk-config \
%else
        --disable-gui \
%endif
%if "%{with_win32}" == "yes"
        --with-win32libdir=%{l_prefix}/libexec/mplayer/codecs/win32 \
        --enable-win32 \
        --enable-qtx \
%else
        --disable-win32 \
%endif
        --disable-libavcodec \
        --disable-libavformat \
        --disable-gcc-checking \
        --enable-largefiles \
        --enable-live \
        --with-livelibdir=`pwd`/live \
        --enable-xvid \
        --enable-freetype \
        --enable-vorbis \
        --enable-menu \
        --enable-jpeg \
        --enable-png \
        --enable-sdl \
        --enable-liblzo \
        --enable-x11 \
        --enable-smb \
        --enable-aa \
        --with-x11incdir=`%{l_rc} --query x11_incdir` \
        --with-x11libdir=`%{l_rc} --query x11_libdir` \
        --with-extraincdir=%{l_prefix}/include/:%{l_prefix}/include/lzo \
        --with-extralibdir=%{l_prefix}/lib/ \
        --with-sdl-config=%{l_prefix}/bin/sdl-config \
        --with-freetype-config=%{l_prefix}/bin/freetype-config \
        --disable-lirc \
        --disable-lircc

    #   fix sloppy library defs for selected platforms
    ARCH_LIB=`grep '^ARCH_LIB' config.mak | \
        sed -e 's;^ARCH_LIB[ \t]*=[ \t]*\(.*\);\1;'`
    case "%{l_platform -t}" in
        *-sunos* )
            if echo $ARCH_LIB | grep '\-pthread[^s]'; then
                ARCH_LIB=`grep '^ARCH_LIB' config.mak | \
                    sed -e 's;^ARCH_LIB[ \t]*=[ \t]*\(.*\)-pthread[^s]\(.*\);\1 -pthreads \2 -ldl -lrt;'`
            fi
            ;;
    esac

    #   temporary hack to fool faad dependencies
    %{l_shtool} subst \
        -e 's;#define FAADVERSION[ \t]*$;#define FAADVERSION 20;g' \
        config.h

    #   build programs
    %{l_make} %{l_mflags}

%install
    rm -rf $RPM_BUILD_ROOT

    #   create installation tree
    %{l_shtool} mkdir -f -p -m 755 \
        $RPM_BUILD_ROOT%{l_prefix}/bin \
        $RPM_BUILD_ROOT%{l_prefix}/etc/mplayer \
        $RPM_BUILD_ROOT%{l_prefix}/man/man1 \
%if "%{with_gui}" == "yes"
        $RPM_BUILD_ROOT%{l_prefix}/share/mplayer/Skin \
%endif
        $RPM_BUILD_ROOT%{l_prefix}/share/mplayer/font \
        $RPM_BUILD_ROOT%{l_prefix}/libexec/mplayer/codecs

    #   install binaries
    %{l_shtool} install -s -c -m 755 \
        mplayer \
        mencoder \
        $RPM_BUILD_ROOT%{l_prefix}/bin/
%if "%{with_gui}" == "yes"
    %{l_shtool} mkln -s -f \
        $RPM_BUILD_ROOT%{l_prefix}/bin/mplayer \
        $RPM_BUILD_ROOT%{l_prefix}/bin/gmplayer
%endif

    #   install manpages
    %{l_shtool} install -c -m 644 \
        DOCS/man/en/mplayer.1 \
        $RPM_BUILD_ROOT%{l_prefix}/man/man1/
    %{l_shtool} mkln -s -f \
        $RPM_BUILD_ROOT%{l_prefix}/man/man1/mplayer.1 \
        $RPM_BUILD_ROOT%{l_prefix}/man/man1/mencoder.1

    #   install configuration files
    %{l_shtool} install -c -m 644 \
        -e 's;^\([a-z]\);# \1;' \
        etc/example.conf \
        $RPM_BUILD_ROOT%{l_prefix}/etc/mplayer/mplayer.conf
    %{l_shtool} install -c -m 644 \
        etc/codecs.conf etc/input.conf etc/menu.conf \
        $RPM_BUILD_ROOT%{l_prefix}/etc/mplayer/

%if "%{with_gui}" == "yes"
    #   install a default skin and several others
    ( cd $RPM_BUILD_ROOT%{l_prefix}/share/mplayer/Skin
      %{l_bzip2} -dc %{SOURCE Blue-%{V_skin_blue}.tar.bz2} | %{l_tar} -xvf -
      %{l_bzip2} -dc %{SOURCE DVDPlayer-%{V_skin_dvdplayer}.tar.bz2} | %{l_tar} -xvf -
      %{l_bzip2} -dc %{SOURCE Industrial-%{V_skin_industrial}.tar.bz2} | %{l_tar} -xvf -
      %{l_bzip2} -dc %{SOURCE OSX-Brushed-%{V_skin_osxbrushed}.tar.bz2} | %{l_tar} -xvf -
      %{l_bzip2} -dc %{SOURCE Orange-%{V_skin_orange}.tar.bz2} | %{l_tar} -xvf -
      %{l_bzip2} -dc %{SOURCE PowerPlayer-%{V_skin_powerplayer}.tar.bz2} | %{l_tar} -xvf -
      %{l_bzip2} -dc %{SOURCE proton-%{V_skin_proton}.tar.bz2} | %{l_tar} -xvf -
      %{l_shtool} mkln -s -f Blue default
    ) || exit $?
%endif

    #   install fonts for OSD and subtitles
    %{l_bzip2} -dc %{SOURCE font-arial-iso-8859-1.tar.bz2} | %{l_tar} -xvf -
    cp font-arial-iso-8859-1/font-arial-24-iso-8859-1/* \
        $RPM_BUILD_ROOT%{l_prefix}/share/mplayer/font/

%if "%{with_win32}" == "yes"
    #   install win32 and quicktime codecs
    ( %{l_shtool} mkdir -p -m 755 \
          $RPM_BUILD_ROOT%{l_prefix}/libexec/mplayer/codecs
      cd $RPM_BUILD_ROOT%{l_prefix}/libexec/mplayer/codecs
      %{l_prefix}/bin/unzip -x %{SOURCE windows-essential-%{V_codecs_essential}.zip}
      mv windows-essential-%{V_codecs_essential} win32
    ) || exit $?
%endif

    #   determine installation files
    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT %{l_files_std} \
        '%config %{l_prefix}/etc/mplayer/*'

%files -f files

%clean
    rm -rf $RPM_BUILD_ROOT

