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
%define       V_real  4.3
%define       V_comp  43
%define       V_patch 5

#   package information
Name:         readline
Summary:      Terminal Line Editing Library
URL:          http://www.gnu.org/software/readline/
Vendor:       Free Software Foundation
Packager:     The OpenPKG Project
Distribution: OpenPKG
Class:        BASE
Group:        Converter
License:      GPL
Version:      %{V_real}.%{V_patch}
Release:      20040706

#   list of sources
Source0:      ftp://ftp.gnu.org/gnu/readline/readline-%{V_real}.tar.gz
Patch0:       ftp://ftp.gnu.org/gnu/readline/readline-%{V_real}-patches/readline%{V_comp}-001
Patch1:       ftp://ftp.gnu.org/gnu/readline/readline-%{V_real}-patches/readline%{V_comp}-002
Patch2:       ftp://ftp.gnu.org/gnu/readline/readline-%{V_real}-patches/readline%{V_comp}-003
Patch3:       ftp://ftp.gnu.org/gnu/readline/readline-%{V_real}-patches/readline%{V_comp}-004
Patch4:       ftp://ftp.gnu.org/gnu/readline/readline-%{V_real}-patches/readline%{V_comp}-005
Patch5:       readline.patch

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
        version   = %{V_real}
        url       = ftp://ftp.gnu.org/gnu/readline/
        regex     = readline-(__VER__)\.tar\.gz
    }
    prog readline:patches = {
        version   = %{V_comp}-00%{V_patch}
        url       = ftp://ftp.gnu.org/gnu/readline/
        regex     = readline-(__VER__)-patches
        url       = ftp://ftp.gnu.org/gnu/readline/readline-__NEWVER__-patches/
        regex     = readline(__VER__)
    }

%prep
    %setup -q -n readline-%{V_real}
    %patch -p0 -P 0 1 2 3 4 5

%build
    CC="%{l_cc}" \
    CFLAGS="%{l_cflags -O}" \
    ./configure \
        --prefix=%{l_prefix} \
        --disable-shared
    %{l_make} %{l_mflags -O}

%install
    rm -rf $RPM_BUILD_ROOT
    %{l_make} %{l_mflags} install DESTDIR=$RPM_BUILD_ROOT
    rm -f $RPM_BUILD_ROOT%{l_prefix}/lib/*.s[ol]*
    rm -f $RPM_BUILD_ROOT%{l_prefix}/info/dir
    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT %{l_files_std}

%files -f files

%clean
    rm -rf $RPM_BUILD_ROOT

