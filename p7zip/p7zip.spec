##
##  p7zip.spec -- OpenPKG RPM Specification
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
Name:         p7zip
Summary:      Archiver for 7-Zip Format
URL:          http://p7zip.sourceforge.net/
Vendor:       Igor Pavlov
Packager:     The OpenPKG Project
Distribution: OpenPKG
Class:        EVAL
Group:        Archiver
License:      LGPL
Version:      4.14.01
Release:      20050124

#   list of sources
Source0:      http://osdn.dl.sourceforge.net/p7zip/p7zip_%{version}_src.tar.bz2
Patch0:       p7zip.patch

#   build information
Prefix:       %{l_prefix}
BuildRoot:    %{l_buildroot}
BuildPreReq:  OpenPKG, openpkg >= 20040130
PreReq:       OpenPKG, openpkg >= 20040130
AutoReq:      no
AutoReqProv:  no

%description
    p7zip is the port of command line interface of the 7-Zip format
    archiving tool (7-zip.org). 7-Zip is a file archiver with highest
    compression ratio.

%track
    prog p7zip = {
        version   = %{version}
        url       = http://prdownloads.sourceforge.net/p7zip/
        regex     = p7zip_(__VER__)_src\.tar\.bz2
    }

%prep
    %setup -q -n p7zip_%{version}
    %patch -p0

%build
    machine=""
    case "%{l_platform -t}" in
        *-freebsd*    ) machine="freebsd_x86"   ;;
        i?86-linux*   ) machine="linux_x86"     ;;
        amd64-linux*  ) machine="linux_amd64"   ;;
        sun*-solaris* ) machine="solaris_sparc" ;;
        i?86-solaris* ) machine="solaris_x86"   ;;
    esac
    if [ ".$machine" != . ]; then
        cp makefile.$machine makefile.machine
    fi
    %{l_make} %{l_mflags -O} -f makefile

%install
    rm -rf $RPM_BUILD_ROOT
    %{l_shtool} mkdir -f -p -m 755 \
        $RPM_BUILD_ROOT%{l_prefix}/bin
    %{l_shtool} install -c -s -m 755 \
        bin/7za $RPM_BUILD_ROOT%{l_prefix}/bin/
    ln  $RPM_BUILD_ROOT%{l_prefix}/bin/7za \
        $RPM_BUILD_ROOT%{l_prefix}/bin/7z
    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT %{l_files_std}

%files -f files

%clean
    rm -rf $RPM_BUILD_ROOT

