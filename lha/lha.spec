##
##  lha.spec -- OpenPKG RPM Specification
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

#   package version
%define       V_major 1
%define       V_minor 14i

#   package information
Name:         lha
Summary:      Archiver using LZW Compression
URL:          http://www2m.biglobe.ne.jp/~dolphin/lha/prog/
Vendor:       Nobutaka Watazaki
Packager:     The OpenPKG Project
Distribution: OpenPKG
Class:        PLUS
Group:        Archiver
License:      PD
Version:      %{V_major}.%{V_minor}
Release:      20041001

#   list of sources
Source0:      http://www2m.biglobe.ne.jp/~dolphin/lha/prog/lha-%{V_major}%{V_minor}.tar.gz
Source1:      lha.1
Patch0:       lha.patch

#   build information
Prefix:       %{l_prefix}
BuildRoot:    %{l_buildroot}
BuildPreReq:  OpenPKG, openpkg >= 20040130
PreReq:       OpenPKG, openpkg >= 20040130
AutoReq:      no
AutoReqProv:  no

%description
    LHA is an archiver using LZW compression. It became popular in the
    Amiga area. This unofficial version of LHA is based on the original
    version 1.00. This version supports extraction & archiving using
    -lh5- & -lh6- as well as extraction using -lh7- algorithm.

%track
    prog lha = {
        version   = %{V_major}%{V_minor}
        url       = http://www2m.biglobe.ne.jp/~dolphin/lha/prog/
        regex     = lha-(__VER__)\.tar\.gz
    }

%prep
    %setup -q -n lha-%{V_major}%{V_minor}
    %patch -p0

%build
    CC="%{l_cc}"
    OPTIMIZE="%{l_cflags -O} -DSUPPORT_LH7 -DMKSTEMP"
    MACHINE="-DSYSTIME_HAS_NO_TM -DEUC -DSYSV_SYSTEM_DIR -DMKTIME"
    %{l_make} %{l_mflags} \
       CC="$CC" OPTIMIZE="$OPTIMIZE" MACHINE="$MACHINE"

%install
    rm -rf $RPM_BUILD_ROOT
    %{l_shtool} mkdir -f -p -m 755 \
        $RPM_BUILD_ROOT%{l_prefix}/bin \
        $RPM_BUILD_ROOT%{l_prefix}/man/man1
    %{l_shtool} install -c -s -m 755 \
        src/lha $RPM_BUILD_ROOT%{l_prefix}/bin/
    %{l_shtool} install -c -m 644 \
        %{SOURCE lha.1} $RPM_BUILD_ROOT%{l_prefix}/man/man1/lha.1
    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT %{l_files_std}

%files -f files

%clean
    rm -rf $RPM_BUILD_ROOT

