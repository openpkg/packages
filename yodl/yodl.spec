##
##  yodl.spec -- OpenPKG RPM Specification
##  Copyright (c) 2000-2005 The OpenPKG Project <http://www.openpkg.org/>
##  Copyright (c) 2000-2005 Ralf S. Engelschall <rse@engelschall.com>
##  Copyright (c) 2000-2005 Cable & Wireless <http://www.cw.com/>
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
Name:         yodl
Summary:      Yet oneOther Documentation Language
URL:          http://www.xs4all.nl/~jantien/yodl/
Vendor:       K. Kubat
Packager:     The OpenPKG Project
Distribution: OpenPKG
Class:        PLUS
Group:        Text
License:      GPL
Version:      1.31.18
Release:      20040615

#   list of sources
Source0:      ftp://ftp.lilypond.org/pub/yodl/development/yodl-%{version}.tar.gz
Patch0:       yodl.patch

#   build information
Prefix:       %{l_prefix}
BuildRoot:    %{l_buildroot}
BuildPreReq:  OpenPKG, openpkg >= 20040130, groff, gcc, make, flex, bison, gettext
PreReq:       OpenPKG, openpkg >= 20040130, groff
AutoReq:      no
AutoReqProv:  no

%description
    Yodl is a package that implements a pre-document language and tools
    to process it. The idea of Yodl is that you write up a document in a
    pre-language, then use the tools (e.g. yodl2html) to convert it to
    some final document language. Current converters are for HTML, ms,
    man, LaTeX SGML and texinfo, plus a poor-man's text converter. Main
    document types are "article", "report", "book" and "manpage". The
    Yodl document language is designed to be easy to use and extensible.

%track
    prog yodl = {
        comment   = "ms: 1.31.18, yodl completely discontinued and removed from servers"
        version   = %{version}
        url       = ftp://ftp.lilypond.org/pub/yodl/development/
        regex     = yodl-(__VER__)\.tar\.gz
    }

%prep
    %setup -q
    %patch -p0
    %{l_shtool} subst \
        -e '/bison_version=/s;sed ;sed -n ;' \
        -e '/bison_version=/s;version 1\.//g; [0-9]\\.\\([0-9.]*\\).*/\\1/p;' \
        configure

%build
    CC="%{l_cc}" \
    CFLAGS="%{l_cflags -O}" \
    CPPFLAGS="%{l_cppflags}" \
    LDFLAGS="%{l_ldflags}" \
    ./configure \
        --prefix=%{l_prefix} \
        --enable-optimise \
        --disable-checking \
        --disable-profiling \
        --disable-debugging
    %{l_make} %{l_mflags -O}

%install
    rm -rf $RPM_BUILD_ROOT
    %{l_make} %{l_mflags} install \
        prefix=$RPM_BUILD_ROOT%{l_prefix} \
        exec_prefix=$RPM_BUILD_ROOT%{l_prefix}
    strip $RPM_BUILD_ROOT%{l_prefix}/bin/* >/dev/null 2>&1 || true
    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT %{l_files_std}

%files -f files

%clean
    rm -rf $RPM_BUILD_ROOT

