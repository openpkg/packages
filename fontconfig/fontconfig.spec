##
##  fontconfig.spec -- OpenPKG RPM Package Specification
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
Name:         fontconfig
Summary:      Font Access Configuration And Customizing
URL:          http://fontconfig.org/
Vendor:       Keith Packard
Packager:     OpenPKG Foundation e.V.
Distribution: OpenPKG Community
Class:        BASE
Group:        XWindow
License:      GPL
Version:      2.6.0
Release:      20080908

#   package options
%option       with_x11  no

#   list of sources
Source0:      http://fontconfig.org/release/fontconfig-%{version}.tar.gz
Patch0:       fontconfig.patch

#   build information
Prefix:       %{l_prefix}
BuildRoot:    %{l_buildroot}
BuildPreReq:  OpenPKG, openpkg >= 20040130, make, gcc, grep
PreReq:       OpenPKG, openpkg >= 20040130
BuildPreReq:  libiconv, freetype, expat
PreReq:       libiconv, freetype, expat
%if "%{with_x11}" == "yes"
BuildPreReq:  X11
PreReq:       X11
%endif
AutoReq:      no
AutoReqProv:  no

%description
    Fontconfig is a library for configuring and customizing font access.
    It contains two essential modules, the configuration module which
    builds an internal configuration from XML files and the matching
    module which accepts font patterns and returns the nearest matching
    font.

%track
    prog fontconfig = {
        version   = %{version}
        url       = http://fontconfig.org/release/
        regex     = fontconfig-(\d+\.\d+\.\d+)\.tar\.gz
    }

%prep
    %setup -q
    %patch -p0

%build
%if "%{with_x11}" == "yes"
    x11inc=`%{l_rc} --query x11_incdir`
    x11lib=`%{l_rc} --query x11_libdir`
%endif
    %{l_shtool} subst \
        -e '/LINENO: error: C[+]* preprocessor/{N;N;N;N;s/.*/:/;}' \
%if "%{with_x11}" == "yes"
        -e "s;/usr/X11R6/lib/X11;$x11lib/X11;g" \
        -e 's;/usr/X11/lib/X11;;g' \
        -e 's;/usr/lib/X11;;g' \
%endif
        configure
    ( echo 'ac_cv_prog_HASDOCBOOK=${ac_cv_prog_HASDOCBOOK=no}'
    ) >config.cache
    CC="%{l_cc}" \
    CFLAGS="%{l_cflags -O}" \
    CPPFLAGS="%{l_cppflags}" \
    LDFLAGS="%{l_ldflags}" \
    LIBS="-liconv" \
    GREP="grep" \
    ./configure \
        --cache-file=./config.cache \
        --prefix=%{l_prefix} \
        --mandir=%{l_prefix}/man \
%if "%{with_x11}" == "yes"
        --with-x \
        --x-includes=$x11inc \
        --x-libraries=$x11lib \
        --with-default-fonts=$x11lib/X11/fonts/TTF \
%else
        --without-x \
%endif
        --with-glib-prefix=%{l_prefix} \
        --with-freetype-config=%{l_prefix}/bin/freetype-config \
        --with-expat=%{l_prefix} \
        --with-confdir=%{l_prefix}/etc/fontconfig \
        --with-docdir=%{l_prefix}/share/fontconfig \
        --with-cache-dir=%{l_prefix}/var/fontconfig \
        --disable-nls \
        --disable-shared
    %{l_make} %{l_mflags -O}

%install
    rm -rf $RPM_BUILD_ROOT
    %{l_shtool} mkdir -f -p -m 755 \
        $RPM_BUILD_ROOT%{l_prefix}/etc/fontconfig \
        $RPM_BUILD_ROOT%{l_prefix}/share/fontconfig
    %{l_make} %{l_mflags} install AM_MAKEFLAGS="DESTDIR=$RPM_BUILD_ROOT"
    strip  $RPM_BUILD_ROOT%{l_prefix}/bin/* >/dev/null 2>&1 || true
    rm -rf $RPM_BUILD_ROOT%{l_prefix}/share/fontconfig/fontconfig-devel
    rm -f  $RPM_BUILD_ROOT%{l_prefix}/share/fontconfig/*.html
    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT \
        %{l_files_std} \
        '%config %{l_prefix}/etc/fontconfig/*.conf' \
        '%config %{l_prefix}/etc/fontconfig/conf.d/*.conf' \
        '%doc %{l_prefix}/share/fontconfig/*.pdf' \
        '%doc %{l_prefix}/share/fontconfig/*.txt'

%files -f files

%clean
    rm -rf $RPM_BUILD_ROOT

%post
    #   update fontconfig cache
    $RPM_INSTALL_PREFIX/bin/fc-cache -f 2>/dev/null || true
    exit 0

