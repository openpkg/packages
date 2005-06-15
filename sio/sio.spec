##
##  sio.spec -- OpenPKG RPM Package Specification
##  Copyright (c) 2000-2005 OpenPKG Foundation e.V. <http://openpkg.net/>
##  Copyright (c) 2000-2005 Ralf S. Engelschall <http://engelschall.com/>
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
Name:         sio
Summary:      I/O Abstraction Library for Layered Stream Communication
URL:          http://www.ossp.org/pkg/lib/sio/
Vendor:       The OSSP Project
Packager:     OpenPKG
Distribution: OpenPKG
Class:        PLUS
Group:        System
License:      MIT/X11-style
Version:      0.9.2
Release:      20050615

#   package options
%option       with_ex    no
%option       with_sa    no
%option       with_bio   no
%option       with_zlib  no

#   list of sources
Source0:      ftp://ftp.ossp.org/pkg/lib/sio/sio-%{version}.tar.gz

#   build information
Prefix:       %{l_prefix}
BuildRoot:    %{l_buildroot}
BuildPreReq:  OpenPKG, openpkg >= 20050615
PreReq:       OpenPKG, openpkg >= 20050615
%if "%{with_ex}" == "yes"
BuildPreReq:  ex
PreReq:       ex
%endif
%if "%{with_sa}" == "yes"
BuildPreReq:  sa
PreReq:       sa
%endif
%if "%{with_bio}" == "yes"
BuildPreReq:  openssl
PreReq:       openssl
%endif
%if "%{with_zlib}" == "yes"
BuildPreReq:  zlib
PreReq:       zlib
%endif
AutoReq:      no
AutoReqProv:  no

%description
    OSSP sio is an I/O abstraction library for layered stream
    communication. It was built to deal efficiently with complex I/O
    protocols and includes capabilities to filter and multiplex data
    streams. Its modular structure is fully supported by the underlying
    OSSP al data buffer library.

%track
    prog sio = {
        version   = %{version}
        url       = ftp://ftp.ossp.org/pkg/lib/sio/
        regex     = sio-(__VER__)\.tar\.gz
    }

%prep
    %setup -q
    %{l_shtool} subst \
        -e '/LINENO: error: C[+]* preprocessor/{N;N;N;N;s/.*/:/;}' \
        configure lib_*/configure
    for i in . ./lib_al/shtool ./lib_sa/shtool; do cp %{l_shtool} $i; done

%build
    CC="%{l_cc}" \
    CFLAGS="%{l_cflags -O}" \
    CPPFLAGS="%{l_cppflags}" \
    LDFLAGS="%{l_ldflags}" \
    ./configure \
        --prefix=%{l_prefix} \
%if "%{with_ex}" == "yes"
        --with-ex=%{l_prefix} \
%endif
%if "%{with_sa}" == "yes"
        --enable-sa \
%endif
%if "%{with_bio}" == "yes"
        --enable-bio \
%endif
%if "%{with_zlib}" == "yes"
        --enable-zlib \
%endif
        --disable-shared
    %{l_make} %{l_mflags}

%install
    rm -rf $RPM_BUILD_ROOT
    %{l_make} %{l_mflags} install DESTDIR=$RPM_BUILD_ROOT
    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT %{l_files_std}

%files -f files

%clean
    rm -rf $RPM_BUILD_ROOT

