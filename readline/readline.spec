##
##  readline.spec -- OpenPKG RPM Specification
##  Copyright (c) 2000-2004 The OpenPKG Project <http://www.openpkg.org/>
##  Copyright (c) 2000-2004 Ralf S. Engelschall <rse@engelschall.com>
##  Copyright (c) 2000-2004 Cable & Wireless <http://www.cw.com/>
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
%define       V_base_real 5.0
%define       V_base_comp 50
%define       V_plvl_raw  5
%define       V_plvl_pad  005

#   package information
Name:         readline
Summary:      Terminal Line Editing Library
URL:          http://cnswww.cns.cwru.edu/~chet/readline/rltop.html
Vendor:       Free Software Foundation
Packager:     The OpenPKG Project
Distribution: OpenPKG
Class:        BASE
Group:        Converter
License:      GPL
Version:      %{V_base_real}.%{V_plvl_raw}
Release:      20041207

#   list of sources
Source0:      ftp://ftp.cwru.edu/pub/bash/readline-%{V_base_real}.tar.gz
Source1:      readline.pc
Patch0:       readline.patch
Patch1:       ftp://ftp.cwru.edu/pub/bash/readline-%{V_base_real}-patches/readline%{V_base_comp}-001
Patch2:       ftp://ftp.cwru.edu/pub/bash/readline-%{V_base_real}-patches/readline%{V_base_comp}-002
Patch3:       ftp://ftp.cwru.edu/pub/bash/readline-%{V_base_real}-patches/readline%{V_base_comp}-003
Patch4:       ftp://ftp.cwru.edu/pub/bash/readline-%{V_base_real}-patches/readline%{V_base_comp}-004
Patch5:       ftp://ftp.cwru.edu/pub/bash/readline-%{V_base_real}-patches/readline%{V_base_comp}-005

#   build information
Prefix:       %{l_prefix}
BuildRoot:    %{l_buildroot}
BuildPreReq:  OpenPKG, openpkg >= 20040130
PreReq:       OpenPKG, openpkg >= 20040130
AutoReq:      no
AutoReqProv:  no

%description
    Readline is a full-featured text terminal line editing library.

%track
    prog readline = {
        version   = %{V_base_real}
        url       = ftp://ftp.cwru.edu/pub/bash/
        regex     = readline-(__VER__)\.tar\.gz
    }
    prog readline:patches = {
        version   = %{V_base_comp}-%{V_plvl_pad}
        url       = ftp://ftp.cwru.edu/pub/bash/readline-%{V_base_real}-patches/
        regex     = readline(\S+-\d+)
    }

%prep
    %setup -q -n readline-%{V_base_real}
    %patch -p0 -P 0 1 2 3 4 5

    #   fix incorrect versioning
    %{l_shtool} subst \
        -e 's;5\.0-rc1;5.0;' \
        configure

%build
    #   configure package
    CC="%{l_cc}" \
    CFLAGS="%{l_cflags -O}" \
    ./configure \
        --prefix=%{l_prefix} \
        --disable-shared

    #   build package
    %{l_make} %{l_mflags -O}

%install
    #   install package
    rm -rf $RPM_BUILD_ROOT
    %{l_make} %{l_mflags} install DESTDIR=$RPM_BUILD_ROOT

    #   strip down installation
    rm -f $RPM_BUILD_ROOT%{l_prefix}/lib/*.s[ol]*
    rm -f $RPM_BUILD_ROOT%{l_prefix}/info/dir

    #   install pkg-config(1) configuration file
    %{l_shtool} mkdir -f -p -m 755 \
        $RPM_BUILD_ROOT%{l_prefix}/lib/pkgconfig
    cp %{SOURCE readline.pc} readline.pc.in
    export CONFIG_FILES="readline.pc"
    export CONFIG_HEADERS=""
    export CONFIG_LINKS=""
    export CONFIG_COMMANDS=""
    ./config.status
    %{l_shtool} install -c -m 644 \
        readline.pc $RPM_BUILD_ROOT%{l_prefix}/lib/pkgconfig/

    #   determine installation files
    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT \
        %{l_files_std} \
        '%not %dir %{l_prefix}/lib/pkgconfig'

%files -f files

%clean
    rm -rf $RPM_BUILD_ROOT

