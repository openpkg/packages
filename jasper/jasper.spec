##
##  jasper.spec -- OpenPKG RPM Package Specification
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
Name:         jasper
Summary:      JPEG 2000 Codec Library
URL:          http://www.ece.uvic.ca/~mdadams/jasper/
Vendor:       Michael D. Adams
Packager:     OpenPKG Foundation e.V.
Distribution: OpenPKG Community
Class:        BASE
Group:        Graphics
License:      MIT
Version:      1.900.0
Release:      20070113

#   list of sources
Source0:      http://www.ece.uvic.ca/~mdadams/jasper/software/jasper-%{version}.zip

#   build information
Prefix:       %{l_prefix}
BuildRoot:    %{l_buildroot}
BuildPreReq:  OpenPKG, openpkg >= 20040130, infozip
PreReq:       OpenPKG, openpkg >= 20040130
BuildPreReq:  jpeg
PreReq:       jpeg
AutoReq:      no
AutoReqProv:  no

%description
    The JasPer Project is an open-source initiative to provide a free
    software-based reference implementation of the codec specified in
    the JPEG-2000 Part-1 standard (ISO/IEC 15444-1).

%track
    prog jasper = {
        version   = %{version}
        url       = http://www.ece.uvic.ca/~mdadams/jasper/
        regex     = jasper-(__VER__)\.zip
    }

%prep
    %setup -q -T -c
    ( cd ..
      %{l_prefix}/bin/unzip -q -x %{SOURCE0}
    ) || exit $?
    %{l_shtool} subst \
        -e 's;[ \t]*/usr/local/lib${libsuff};;g' \
        -e 's;[ \t]*-I/usr/local/include;;g' \
        -e 's;[ \t]*/usr/local/include/X11R[4-6];;g' \
        -e 's;[ \t]*/usr/local/include/X11;;g' \
        -e 's;[ \t]*/usr/local/include;;g' \
        -e 's;[ \t]*-L/usr/local/lib;;g' \
        -e 's;[ \t]*/usr/local/lib;;g' \
        -e 's;[ \t]*/usr/local/X11[^/]*/include;;g' \
        -e 's;[ \t]*/usr/local/x11r5/include;;g' \
        -e '/LINENO: error: C[+]* preprocessor/{N;N;N;N;s/.*/:/;}' \
        configure

%build
    CC="%{l_cc}" \
    CFLAGS="%{l_cflags -O}" \
    CPPFLAGS="%{l_cppflags}" \
    LDFLAGS="%{l_ldflags}" \
    ./configure \
        --prefix=%{l_prefix} \
        --disable-opengl \
        --disable-shared
    %{l_make} %{l_mflags -O}

%install
    rm -rf $RPM_BUILD_ROOT
    %{l_make} %{l_mflags} install AM_MAKEFLAGS="DESTDIR=$RPM_BUILD_ROOT"
    strip $RPM_BUILD_ROOT%{l_prefix}/bin/* >/dev/null 2>&1 || true
    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT %{l_files_std}

%files -f files

%clean
    rm -rf $RPM_BUILD_ROOT

