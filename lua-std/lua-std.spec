##
##  lua-std.spec -- OpenPKG RPM Package Specification
##  Copyright (c) 2000-2009 OpenPKG Foundation e.V. <http://openpkg.net/>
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
%define       V_lua    5.1
%define       V_std    11
%define       V_subdir 3987

#   package information
Name:         lua-std
Summary:      Lua Extension: Standard Libraries
URL:          http://luaforge.net/projects/stdlib/
Vendor:       Reuben Thomas et al.
Packager:     OpenPKG Foundation e.V.
Distribution: OpenPKG Community
Class:        EVAL
Group:        Language
License:      MIT
Version:      %{V_std}
Release:      20090316

#   list of sources
Source0:      http://luaforge.net/frs/download.php/%{V_subdir}/stdlib-%{V_std}.tar.gz

#   build information
Prefix:       %{l_prefix}
BuildRoot:    %{l_buildroot}
BuildPreReq:  OpenPKG, openpkg >= 20060823, gcc
PreReq:       OpenPKG, openpkg >= 20060823
BuildPreReq:  lua
PreReq:       lua, lua-regex
AutoReq:      no
AutoReqProv:  no

%description
    This is the Lua extension package for standard library functions.

%track
    prog lua-std = {
        version   = %{V_std}
        url       = http://luaforge.net/frs/?group_id=174
        regex     = stdlib-(__VER__)\.tar\.gz
    }
    prog lua-std:subdir = {
        version   = %{V_subdir}
        url       = http://luaforge.net/frs/?group_id=174
        regex     = download\.php/(\d+)/stdlib-(__VER__)\.tar\.gz
    }

%prep
    %setup -q -n stdlib

%build

%install
    rm -rf $RPM_BUILD_ROOT
    %{l_shtool} mkdir -f -p -m 755 \
        $RPM_BUILD_ROOT%{l_prefix}/share/lua/%{V_lua}
    %{l_shtool} install -c -m 644 \
        modules/* $RPM_BUILD_ROOT%{l_prefix}/share/lua/%{V_lua}/
    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT %{l_files_std}

%files -f files

%clean
    rm -rf $RPM_BUILD_ROOT

