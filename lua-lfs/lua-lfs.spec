##
##  lua-lfs.spec -- OpenPKG RPM Package Specification
##  Copyright (c) 2000-2023 OpenPKG Project <http://openpkg.org/>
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
%define       V_lua      5.4
%define       V_lfs_opkg 1.8.0
%define       V_lfs_dist 1_8_0

#   package information
Name:         lua-lfs
Summary:      Lua Filesystem Library
URL:          https://github.com/keplerproject/luafilesystem/
Vendor:       Kepler Project
Packager:     OpenPKG Project
Distribution: OpenPKG Community
Class:        EVAL
Group:        Language
License:      MIT
Version:      %{V_lfs_opkg}
Release:      20211227

#   list of sources
Source0:      https://github.com/keplerproject/luafilesystem/archive/refs/tags/v%{V_lfs_dist}.tar.gz
Patch0:       lua-lfs.patch

#   build information
BuildPreReq:  OpenPKG, openpkg >= 20160101
PreReq:       OpenPKG, openpkg >= 20160101, lua

%description
    Luacheck is a static analyzer and a linter for Lua. Luacheck detects
    various issues such as usage of undefined global variables, unused
    variables and values, accessing uninitialized variables, unreachable
    code and more. Most aspects of checking are configurable: there are
    options for defining custom project-related globals, for selecting
    set of standard globals (version of Lua standard library), for
    filtering warnings by type and name of related variable, etc. The
    options can be used on the command line, put into a config or
    directly into checked files as Lua comments.

%track
    prog lua-lfs = {
        version   = %{V_lfs_dist}
        url       = https://github.com/keplerproject/luafilesystem/tags
        regex     = v(__VER__)\.tar\.gz
    }

%prep
    %setup -q -n luafilesystem-%{V_lfs_dist}
    %patch -p0

%build
    %{l_shtool} subst -e 's;^PREFIX=.*;PREFIX=%{l_prefix};g' config
    %{l_make} %{l_mflags} \
        PREFIX=%{l_prefix} \
        CC="%{l_cc}"

%install
    %{l_shtool} mkdir -f -p -m 755 \
        $RPM_BUILD_ROOT%{l_prefix}/bin \
        $RPM_BUILD_ROOT%{l_prefix}/lib/lua/%{V_lua}
    %{l_shtool} install -c -m 755 \
        src/lfs.so $RPM_BUILD_ROOT%{l_prefix}/lib/lua/%{V_lua}/
    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT %{l_files_std}

%files -f files

%clean

