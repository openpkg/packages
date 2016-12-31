##
##  mercury.spec -- OpenPKG RPM Package Specification
##  Copyright (c) 2000-2017 OpenPKG Foundation e.V. <http://openpkg.net/>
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
Name:         mercury
Summary:      Mercury Programming Language
URL:          http://www.mercurylang.org/
Vendor:       University of Melbourne
Packager:     OpenPKG Foundation e.V.
Distribution: OpenPKG Community
Class:        EVAL
Group:        Language
License:      GPL/LGPL
Version:      14.01.1
Release:      20161211

#   list of sources
Source0:      http://dl.mercurylang.org/release/mercury-srcdist-%{version}.tar.gz

#   build information
BuildPreReq:  OpenPKG, openpkg >= 20160101, gcc, bison, flex, texinfo, texinfo::with_perl = yes
PreReq:       OpenPKG, openpkg >= 20160101
BuildPreReq:  readline
PreReq:       readline

%description
    Mercury is a pure logic programming language intended for the
    creation of large, fast, reliable programs. The syntax of Mercury is
    based on the syntax of Prolog, but semantically the two languages
    are very different due to Mercury's purity, its type, mode,
    determinism and module systems.

%track
    prog mercury = {
        version   = %{version}
        url       = http://dl.mercurylang.org/index.html
        regex     = mercury-srcdist-(\d+\.\d+\.\d+)\.tar\.gz
    }

%prep
    %setup -q -n mercury-srcdist-%{version}

%build
    mkdir tool
    for tool in gcc g++ c%{l_nil}c c++; do
        ( echo "#!/bin/sh"
          echo "exec %{l_prefix}/bin/$tool %{l_cflags -O} %{l_cppflags} %{l_ldflags} \${1+\"\$@\"}"
        ) >tool/$tool
        chmod a+x tool/$tool
    done
    PATH="`pwd`/tool:$PATH"
    ./configure \
        --prefix=%{l_prefix} \
        --with-cc=%{l_cc} \
        --disable-dynamic-link \
        --disable-shared \
        --disable-nls \
        --with-readline \
        --without-hwloc \
        --disable-most-grades \
        --disable-dotnet-grades \
        --disable-csharp-grade \
        --disable-java-grade \
        --disable-erlang-grade
    %{l_make} %{l_mflags -O}

%install
    %{l_make} %{l_mflags} install DESTDIR=$RPM_BUILD_ROOT
    strip $RPM_BUILD_ROOT%{l_prefix}/bin/* >/dev/null 2>&1 || true
    rm -f $RPM_BUILD_ROOT%{l_prefix}/bin/*.bat >/dev/null 2>&1 || true
    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT %{l_files_std}

%files -f files

%clean

