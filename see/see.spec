##
##  see.spec -- OpenPKG RPM Package Specification
##  Copyright (c) 2000-2009 OpenPKG Foundation e.V. <http://openpkg.net/>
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
Name:         see
Summary:      Simple ECMAScript Engine (SEE)
URL:          http://www.adaptive-enterprises.com.au/~d/software/see/
Vendor:       David Leonard
Packager:     OpenPKG Foundation e.V.
Distribution: OpenPKG Community
Class:        EVAL
Group:        Language
License:      BSD
Version:      3.0.1376
Release:      20080211

#   package options
%option       with_gc        yes
%option       with_pcre      yes
%option       with_readline  no

#   list of sources
Source0:      http://www.adaptive-enterprises.com.au/~d/software/see/see-%{version}.tar.gz
Patch0:       see.patch

#   build information
Prefix:       %{l_prefix}
BuildRoot:    %{l_buildroot}
BuildPreReq:  OpenPKG, openpkg >= 20060823
PreReq:       OpenPKG, openpkg >= 20060823
%if "%{with_gc}" == "yes"
BuildPreReq:  gc
PreReq:       gc
%endif
%if "%{with_pcre}" == "yes"
BuildPreReq:  pcre
PreReq:       pcre
%endif
%if "%{with_readline}" == "yes"
BuildPreReq:  readline
PreReq:       readline
%endif
AutoReq:      no
AutoReqProv:  no

%description
    ECMAScript is a standardized language also known variously as
    JavaScript, JScript, and LiveScript. SEE is a library that provides
    a parser and runtime environment for this language. It conforms to
    ECMAScript Edition 3, and to JavaScript 1.5, with some compatibility
    switches for earlier versions of JavaScript and Microsoft's JScript.

%track
    prog see = {
        version   = %{version}
        url       = http://www.adaptive-enterprises.com.au/~d/software/see/
        regex     = see-(__VER__)\.tar\.gz
    }

%prep
    %setup -q
    %patch -p0

%build
    CC="%{l_cc}" \
    CFLAGS="%{l_cflags -O}" \
    CPPFLAGS="%{l_cppflags}" \
    LDFLAGS="%{l_ldflags}" \
    ./configure \
        --prefix=%{l_prefix} \
        --enable-full-unicode \
        --enable-parser-print \
        --enable-parser-visit \
        --enable-bytecode \
        --enable-ast-eval \
        --disable-ssp-example \
        --enable-longjmperror \
        --disable-native-dtoa \
%if "%{with_gc}" == "yes"
        --with-boehm-gc \
%else
        --without-boehm-gc \
%endif
%if "%{with_pcre}" == "yes"
        --with-pcre \
%else
        --without-pcre \
%endif
%if "%{with_readline}" == "yes"
        --with-readline \
%else
        --without-readline \
%endif
        --enable-shared \
        --enable-static
    %{l_make} %{l_mflags -O}

%install
    rm -rf $RPM_BUILD_ROOT
    %{l_make} %{l_mflags} install AM_MAKEFLAGS="DESTDIR=$RPM_BUILD_ROOT"
    rm -f $RPM_BUILD_ROOT%{l_prefix}/lib/libsee.so*
    rm -f $RPM_BUILD_ROOT%{l_prefix}/lib/libsee.la
    rm -f $RPM_BUILD_ROOT%{l_prefix}/lib/see/*.a
    rm -f $RPM_BUILD_ROOT%{l_prefix}/lib/see/*.la
    strip $RPM_BUILD_ROOT%{l_prefix}/bin/* >/dev/null 2>&1 || true
    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT %{l_files_std}

%files -f files

%clean
    rm -rf $RPM_BUILD_ROOT

