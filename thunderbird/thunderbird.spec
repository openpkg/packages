##
##  thunderbird.spec -- OpenPKG RPM Package Specification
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
Name:         thunderbird
Summary:      Graphical Mail Client
URL:          http://www.mozilla.org/products/thunderbird/
Vendor:       The Mozilla Project
Packager:     OpenPKG Foundation e.V.
Distribution: OpenPKG Community
Class:        JUNK
Group:        Web
License:      MPL
Version:      1.0.7
Release:      20070102

#   package options
%option       with_optimize   yes
%option       with_svg        no

#   list of sources
Source0:      ftp://ftp.mozilla.org/pub/mozilla.org/thunderbird/releases/%{version}/source/thunderbird-%{version}-source.tar.bz2
Source1:      thunderbird.sh
Source2:      thunderbird.pod
Patch0:       thunderbird.patch

#   build information
Prefix:       %{l_prefix}
BuildRoot:    %{l_buildroot}
BuildPreReq:  OpenPKG, openpkg >= 20040130, make, gcc, perl, pkgconfig
PreReq:       OpenPKG, openpkg >= 20040130, xsel, wmctrl
BuildPreReq:  X11, glib, gtk, png, jpeg, orbit, libiconv
PreReq:       X11, glib, gtk, png, jpeg, orbit, libiconv
BuildPreReq:  infozip, zlib, openssl, freetype
PreReq:       infozip, zlib, openssl, freetype
%if "%{with_svg}" == "yes"
BuildPreReq:  cairo, cairo::with_x11 = yes
PreReq:       cairo, cairo::with_x11 = yes
%endif
AutoReq:      no
AutoReqProv:  no

%description
    Setting a new standard for email software, Thunderbird is Mozilla
    organizations' next generation standalone email and newsgroup
    client. Lightweight, fast, and extensible, it can be used as a
    companion to the Mozilla Firefox browser or simply by itself.

    Furthermore, Thunderbird makes emailing safer, faster, and easier
    than ever before with the industry's best implementations of
    features such as intelligent spam filters, built-in RSS reader,
    quick search, and much more.

%track
    prog thunderbird = {
        disabled
        comment   = "rse: JUNK class, so not need to track"
        version   = %{version}
        url       = ftp://ftp.mozilla.org/pub/mozilla.org/thunderbird/releases/
        regex     = (\d+\.\d+(\.\d+)+)
        url       = ftp://ftp.mozilla.org/pub/mozilla.org/thunderbird/releases/__NEWVER__/source/
        regex     = thunderbird-(__VER__)-source\.tar\.bz2
    }

%prep
    #   extract source distribution
    %setup -q -n mozilla

    #   patch source distribution
    %patch -p0

    #   strip down source distribution (save disk space)
    find . -type d -name "CVS" -print | xargs rm -rf
    find . -type d -name "macbuild" -print | xargs rm -rf
    find . -type f -name ".cvsignore" -print | xargs rm -f
    find . -type f -name "makefile.win" -print | xargs rm -f
    find . -type f -name "MANIFEST" -print | xargs rm -f
    rm -rf build/package

%build
    #   determine X11 paths
    x11_libdir=`%{l_rc} --query x11_libdir`
    x11_incdir=`%{l_rc} --query x11_incdir`

    #   determine build flags
    CC="%{l_cc}"
    CXX="%{l_cxx}"
    CFLAGS="%{l_cflags} %{l_cppflags} -I${x11_incdir}"
    CXXFLAGS="%{l_cxxflags} -Wno-deprecated %{l_cppflags} -I${x11_incdir}"
    CPPFLAGS="%{l_cppflags glib} -I${x11_incdir}"
    LDFLAGS="-L`pwd`/dist/bin -L`pwd`/dist/lib -L`pwd`/dist/lib/components"
    LDFLAGS="$LDFLAGS %{l_ldflags} -L${x11_libdir}"
    LIBS="`%{l_prefix}/bin/gtk-config --libs`"
    GLIB_CONFIG="%{l_prefix}/bin/glib-config"
    GTK_CONFIG="%{l_prefix}/bin/gtk-config"
    LIBIDL_CONFIG="%{l_prefix}/bin/libIDL-config"
    PERL="%{l_prefix}/bin/perl"
    MOZILLA_OFFICIAL=1
    BUILD_OFFICIAL=1
    MOZ_THUNDERBIRD=1
    export CC CXX CFLAGS CXXFLAGS CPPFLAGS LDFLAGS LIBS
    export GLIB_CONFIG GTK_CONFIG LIBIDL_CONFIG
    export MOZILLA_OFFICIAL BUILD_OFFICIAL
    export MOZ_THUNDERBIRD

    #   configure source
    ./configure \
        --prefix=%{l_prefix} \
        --libdir=%{l_prefix}/lib/thunderbird \
        --with-default-mozilla-five-home=%{l_prefix}/lib/thunderbird \
        --includedir=%{l_prefix}/include/thunderbird \
        --with-x \
        --x-includes=`%{l_rc} --query x11_incdir` \
        --x-libraries=`%{l_rc} --query x11_libdir` \
        --enable-default-toolkit=gtk \
        --enable-toolkit-gtk \
        --disable-toolkit-qt \
        --disable-toolkit-xlib \
        --with-gtk-prefix=%{l_prefix} \
        --with-glib-prefix=%{l_prefix} \
        --with-libIDL-prefix=%{l_prefix} \
        --with-system-jpeg=%{l_prefix} \
        --with-system-png=%{l_prefix} \
        --with-system-zlib=%{l_prefix} \
        --with-ft-prefix=%{l_prefix} \
        --with-user-appdir=.thunderbird \
        --enable-extensions=default \
        --enable-jsd \
        --enable-crypto \
        --enable-chrome-format=jar \
%if "%{with_svg}" == "yes"
        --enable-svg \
        --enable-svg-renderer-cairo \
%else
        --disable-svg \
%endif
        --enable-static \
        --enable-strip \
%if "%{with_optimize}" == "yes"
        --enable-optimize="-O2" \
%else
        --disable-optimize \
%endif
        --enable-mailnews \
        --enable-composer \
        --disable-browser \
        --disable-xft \
        --disable-freetype2 \
        --disable-xinerama \
        --disable-shared \
        --disable-tests \
        --disable-ldap \
        --disable-accessibility \
        --disable-debug \
        --disable-dtd-debug \
        --disable-pedantic \
        --disable-auto-deps \
        --disable-md \
        --disable-cpp-exceptions \
        --disable-cpp-rtti \
        --disable-xterm-updates \
        --disable-elf-dynstr-gc \
        --disable-installer \
        --disable-profilesharing \
        --enable-single-profile \
        --with-pthreads

    #   build program
    %{l_make} %{l_mflags}

    #   post adjustments to built program
    ( cd dist/bin
      #   prepare for multi-user usage
      LD_LIBRARY_PATH=.; export LD_LIBRARY_PATH
      MOZILLA_FIVE_HOME=.; export MOZILLA_FIVE_HOME
      ./regxpcom || true
      ./regchrome || true
      touch chrome/user-skins.rdf chrome/user-locales.rdf

      #   re-adjust paths to reflect final location
      %{l_shtool} subst \
          -e "s;`pwd`;%{l_prefix}/lib/thunderbird;" \
          components/xpti.dat components/compreg.dat

      #   strip down installation tree
      find . -type d -depth -print | xargs rmdir >/dev/null 2>&1 || true
      rm -f mozilla-config mkdepend nsinstall bloaturls.txt TestGtk* LICENSE README
      rm -rf res/samples

      #   workaround run-time startup problems
      mkdir .autoreg >/dev/null 2>&1 || true
    ) || exit $?

    #   generate manual page for startup convenience wrapper
    %{l_prefix}/bin/pod2man \
        --section=1 --quotes=none \
        --release="Mozilla %{version}" --center="%{packager}" \
        %{SOURCE thunderbird.pod} >thunderbird.1

%install
    rm -rf $RPM_BUILD_ROOT

    #   generate temporary installation tree
    %{l_shtool} mkdir -f -p -m 755 \
        $RPM_BUILD_ROOT%{l_prefix}/bin \
        $RPM_BUILD_ROOT%{l_prefix}/lib/thunderbird \
        $RPM_BUILD_ROOT%{l_prefix}/man/man1

    #   move files into temporary installation tree
    ( cd dist/bin && %{l_tar} -chf - . ) |\
        ( cd $RPM_BUILD_ROOT%{l_prefix}/lib/thunderbird && %{l_tar} -xf - ) || exit $?

    #   add startup convenience wrapper
    %{l_shtool} install -c -m 755 %{l_value -s -a} \
        %{SOURCE thunderbird.sh} $RPM_BUILD_ROOT%{l_prefix}/bin/thunderbird
    %{l_shtool} install -c -m 644 \
        thunderbird.1 $RPM_BUILD_ROOT%{l_prefix}/man/man1/

    #   determine installation files
    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT %{l_files_std}

%files -f files

%clean
    rm -rf $RPM_BUILD_ROOT

