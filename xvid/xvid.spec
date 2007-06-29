##
##  xvid.spec -- OpenPKG RPM Package Specification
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
Name:         xvid
Summary:      MPEG-4 Encoding/Decoding Library
URL:          http://www.xvid.org/
Vendor:       The XVID Team
Packager:     OpenPKG Foundation e.V.
Distribution: OpenPKG Community
Class:        EVAL
Group:        Graphics
License:      GPL
Version:      1.1.3
Release:      20070629

#   package options
%option       with_asm  no

#   list of sources
Source0:      http://downloads.xvid.org/downloads/xvidcore-%{version}.tar.bz2

#   build information
Prefix:       %{l_prefix}
BuildRoot:    %{l_buildroot}
BuildPreReq:  OpenPKG, openpkg >= 20040130, make, gcc
PreReq:       OpenPKG, openpkg >= 20040130
%if "%{with_asm}" == "yes"
BuildPreReq:  nasm
%endif
AutoReq:      no
AutoReqProv:  no

%description
    XviD is a high performance and high quality MPEG-4 video decoding
    and encoding library.

%track
    prog xvid = {
        comment   = "cs: fix in %prep section probably obsolete with next vendor release"
        version   = %{version}
        url       = http://www.xvid.org/downloads.html
        regex     = xvidcore-(\d+\.\d+\.\d+)\.tar\.bz2
    }

%prep
    %setup -q -n xvidcore-%{version}

    #   fix broken string in release 1.1.1
    %{l_shtool} subst \
        -e 's/\(info->build = "xvid-1.1.1\);/\1";/' \
        src/xvid.c

%build
    ( cd build/generic
      CC="%{l_cc}" \
      CFLAGS="%{l_cflags -O}" \
      CPPFLAGS="%{l_cppflags}" \
      LDFLAGS="%{l_ldflags}" \
      ./configure \
          --prefix=%{l_prefix} \
%if "%{with_asm}" == "yes"
          --enable-assembly
%else
          --disable-assembly
%endif
      %{l_make} %{l_mflags -O}
    ) || exit $?

%install
    rm -rf $RPM_BUILD_ROOT
    ( cd build/generic
      %{l_make} %{l_mflags} install \
          prefix=$RPM_BUILD_ROOT%{l_prefix} \
          exec_prefix=$RPM_BUILD_ROOT%{l_prefix}
    ) || exit $?
    rm -f $RPM_BUILD_ROOT%{l_prefix}/lib/libxvidcore.so*
    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT %{l_files_std}

%files -f files

%clean
    rm -rf $RPM_BUILD_ROOT

