##
##  styx.spec -- OpenPKG RPM Package Specification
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
Name:         styx
Summary:      Scanner & Parser Generator
URL:          http://www.speculate.de/styx/
Vendor:       Lars Dölle, Heike Manns
Packager:     OpenPKG Foundation e.V.
Distribution: OpenPKG Community
Class:        EVAL
Group:        CompilerCompiler
License:      GPL
Version:      1.7.5
Release:      20070128

#   list of sources
Source0:      http://speculate.de/styx/styx-%{version}.tar.gz
Patch0:       styx.patch

#   build information
Prefix:       %{l_prefix}
BuildRoot:    %{l_buildroot}
BuildPreReq:  OpenPKG, openpkg >= 20040130, make, gcc
PreReq:       OpenPKG, openpkg >= 20040130
BuildPreReq:  libiconv
PreReq:       libiconv
AutoReq:      no
AutoReqProv:  no

%description
    Styx is a scanner/parser generator designed to address some
    shortcomings of the traditional lex/yacc combination. It has unique
    features like automatic derivation of depth grammar, production of
    the derivation tree including it's C interface, preservation of full
    source information and pretty printing to faciliate source-source
    translation, persistence to aid rapid interpreter writing. For
    application in contemporary computing environments, it supports
    unicode, reentrancy and offers thread-safeness.

%track
    prog styx = {
        version   = %{version}
        url       = http://speculate.de/styx/en/download.html
        regex     = styx-(__VER__)\.tar\.gz
    }

%prep
    %setup -q
    %patch -p0
    find . -name "*.[ch]" -print |\
    xargs %{l_shtool} subst -e 's;<malloc.h>;<stdlib.h>;'
    rm -f config.cache

%build
    CC="%{l_cc}" \
    CFLAGS="%{l_cflags -O}" \
    CPPFLAGS="%{l_cppflags}" \
    LDFLAGS="%{l_ldflags}" \
    LIBS="-liconv" \
    ./configure \
        --prefix=%{l_prefix} \
        --datadir=%{l_prefix}/share/styx \
        --disable-shared
    %{l_make} %{l_mflags}

%install
    rm -rf $RPM_BUILD_ROOT
    %{l_make} %{l_mflags} install \
        prefix=$RPM_BUILD_ROOT%{l_prefix} \
        exec_prefix=$RPM_BUILD_ROOT%{l_prefix} \
        datadir=$RPM_BUILD_ROOT%{l_prefix}/share/styx
    mkdir $RPM_BUILD_ROOT%{l_prefix}/include/styx
    mv $RPM_BUILD_ROOT%{l_prefix}/include/*.h \
       $RPM_BUILD_ROOT%{l_prefix}/include/styx/
    rm -rf $RPM_BUILD_ROOT%{l_prefix}/tutorial
    strip $RPM_BUILD_ROOT%{l_prefix}/bin/* >/dev/null 2>&1 || true
    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT %{l_files_std}

%files -f files

%clean
    rm -rf $RPM_BUILD_ROOT

