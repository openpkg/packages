##
##  unrar.spec -- OpenPKG RPM Specification
##  Copyright (c) 2000-2002 Cable & Wireless Deutschland GmbH
##  Copyright (c) 2000-2002 The OpenPKG Project <http://www.openpkg.org/>
##  Copyright (c) 2000-2002 Ralf S. Engelschall <rse@engelschall.com>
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

%define       V_real  2.50
%define       V_src   250

#   package information
Name:         unrar
Summary:      Extracting Tool for RAR Format Files
URL:          ftp://ftp.elf.stuba.sk/pub/pc/pack/
Vendor:       Eugene Roshal
Packager:     The OpenPKG Project
Distribution: OpenPKG [PLUS]
Group:        Archiver
License:      freely distributable
Version:      %{V_real}
Release:      20020321

#   list of sources
Source0:      ftp://ftp.elf.stuba.sk/pub/pc/pack/unrar%{V_src}.zip

#   build information
Prefix:       %{l_prefix}
BuildRoot:    %{l_buildroot}
BuildPreReq:  OpenPKG, openpkg >= 20020206, infozip
PreReq:       OpenPKG, openpkg >= 20020206
AutoReq:      no
AutoReqProv:  no

%description
    The unRAR utility is a program for extracting, testing and viewing the
    contents of archives created with the RAR archiver, version 1.50 and
    above.

    Options: none

%prep
    (   cd $RPM_BUILD_DIR
        rm -rf %{name}-%{version}
        %{l_prefix}/bin/unzip -q %{SOURCE0}
    )

%build
    (   cd $RPM_BUILD_DIR/%{name}-%{version}/src
        cflags=""
        case "%{l_target}" in
            sparc*-* ) cflags="$cflags -DNON_INTEL_BYTE_ORDER" ;;
        esac
        %{l_cc} %{l_cflags -O} $cflags -o unrar unrar.c
    )

%install
    rm -rf $RPM_BUILD_ROOT
    (   cd $RPM_BUILD_DIR/%{name}-%{version}/src
        %{l_shtool} mkdir -f -p -m 755 $RPM_BUILD_ROOT%{l_prefix}/bin
        %{l_shtool} install -c -s -m 755 unrar $RPM_BUILD_ROOT%{l_prefix}/bin/
    )
    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT %{l_files_std}

%files -f files

%clean
    rm -rf $RPM_BUILD_ROOT

