##
##  smalltalk.spec -- OpenPKG RPM Package Specification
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
Name:         smalltalk
Summary:      GNU Smalltalk
URL:          http://www.gnu.org/software/smalltalk/
Vendor:       Paolo Bonzini
Packager:     OpenPKG Foundation e.V.
Distribution: OpenPKG Community
Class:        EVAL
Group:        Language
License:      GPL
Version:      2.3.4
Release:      20070528

#   list of sources
Source0:      ftp://ftp.gnu.org/gnu/smalltalk/smalltalk-%{version}.tar.gz
Patch0:       smalltalk.patch

#   build information
Prefix:       %{l_prefix}
BuildRoot:    %{l_buildroot}
BuildPreReq:  OpenPKG, openpkg >= 20020206
PreReq:       OpenPKG, openpkg >= 20020206
AutoReq:      no
AutoReqProv:  no

%description
    GNU Smalltalk is a free implementation of the Smalltalk-80 language
    which runs on most versions on Unix and, in general, everywhere you
    can find a POSIX-compliance library. An uncommon feature of it is
    that it is well-versed to scripting tasks and headless processing.

%track
    prog smalltalk = {
        version   = %{version}
        url       = ftp://ftp.gnu.org/gnu/smalltalk/
        regex     = smalltalk-(__VER__)\.tar\.gz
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
        --mandir=%{l_prefix}/man \
        --infodir=%{l_prefix}/info \
        --without-gmp \
        --enable-shared
    %{l_make} %{l_mflags -O}

%install
    rm -rf $RPM_BUILD_ROOT
    %{l_make} %{l_mflags} install AM_MAKEFLAGS="DESTDIR=$RPM_BUILD_ROOT"
    strip $RPM_BUILD_ROOT%{l_prefix}/bin/* >/dev/null 2>&1 || true
    rm -f $RPM_BUILD_ROOT%{l_prefix}/info/dir
    rm -f $RPM_BUILD_ROOT%{l_prefix}/include/sigsegv.h
    rm -f $RPM_BUILD_ROOT%{l_prefix}/share/aclocal/snprintfv.m4
    rm -rf $RPM_BUILD_ROOT%{l_prefix}/include/snprintfv
    mv $RPM_BUILD_ROOT%{l_prefix}/bin/gst \
       $RPM_BUILD_ROOT%{l_prefix}/lib/smalltalk/gst
    ( echo "#!/bin/sh"
      echo "LD_LIBRARY_PATH=%{l_prefix}/lib:/lib:/usr/lib"
      echo "export LD_LIBRARY_PATH"
      echo "exec %{l_prefix}/lib/gst \${1+\"\$@\"}"
    ) >$RPM_BUILD_ROOT%{l_prefix}/bin/gst
    chmod 755 $RPM_BUILD_ROOT%{l_prefix}/bin/gst
    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT %{l_files_std}

%files -f files

%clean
    rm -rf $RPM_BUILD_ROOT

