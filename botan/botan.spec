##
##  botan.spec -- OpenPKG RPM Package Specification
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

#   package version
%define       V_major 1.7
%define       V_minor 2

#   package information
Name:         botan
Summary:      C++ Cryptography Library
URL:          http://botan.randombit.net/
Vendor:       The Botan Project
Packager:     OpenPKG Foundation e.V.
Distribution: OpenPKG Community
Class:        EVAL
Group:        Cryptography
License:      BSD
Version:      %{V_major}.%{V_minor}
Release:      20071026

#   list of sources
Source0:      http://files.randombit.net/botan/archive/v%{V_major}/Botan-%{version}.tgz
Patch0:       botan.patch

#   build information
Prefix:       %{l_prefix}
BuildRoot:    %{l_buildroot}
BuildPreReq:  OpenPKG, openpkg >= 20060823, gcc, gcc::with_cxx = yes
PreReq:       OpenPKG, openpkg >= 20060823
AutoReq:      no
AutoReqProv:  no

%description
    Botan is a C++ cryptography library, providing a wide variety of
    cryptographic algorithms, formats, and protocols.

%track
    prog botan = {
        version   = %{version}
        url       = http://botan.randombit.net/download.php
        regex     = Botan-(__VER__)\.tgz
    }

%prep
    %setup -q -n Botan-%{version}
    %patch -p0

%build
    perl -p -i.bak -e \
        's;(0x[\da-fA-F]{16});\1ULL;g' \
        src/*.cpp
    rm -f src/*.bak
    %{l_shtool} subst \
        -e 's;-mcpu=;-mtune=;g' \
        misc/config/cc/gcc
    CC="gcc" \
    perl ./configure.pl \
        --prefix=%{l_prefix} \
        --docdir=share/botan \
        --disable-shared
    %{l_make} %{l_mflags -O}

%install
    rm -rf $RPM_BUILD_ROOT
    %{l_make} %{l_mflags} install \
        INSTALLROOT=$RPM_BUILD_ROOT%{l_prefix} \
        OWNER=`%{l_shtool} echo -e '%u'` \
        GROUP=`%{l_shtool} echo -e '%g'`
    rm -f $RPM_BUILD_ROOT%{l_prefix}/share/botan/*.txt
    rm -f $RPM_BUILD_ROOT%{l_prefix}/share/botan/*.tex
    rm -f $RPM_BUILD_ROOT%{l_prefix}/share/botan/*.asc
    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT \
        %{l_files_std} \
        '%doc %{l_prefix}/share/botan/*.pdf'

%files -f files

%clean
    rm -rf $RPM_BUILD_ROOT

