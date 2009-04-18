##
##  lua-socket.spec -- OpenPKG RPM Package Specification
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
%define       V_socket 2.0.2
%define       V_subdir 2664

#   package information
Name:         lua-socket
Summary:      Lua Extension: POSIX API
URL:          http://luaforge.net/projects/luasocket/
Vendor:       Diego Nehab
Packager:     OpenPKG Foundation e.V.
Distribution: OpenPKG Community
Class:        EVAL
Group:        Language
License:      MIT
Version:      %{V_socket}
Release:      20080608

#   list of sources
Source0:      http://luaforge.net/frs/download.php/%{V_subdir}/luasocket-%{V_socket}.tar.gz
Patch0:       lua-socket.patch

#   build information
Prefix:       %{l_prefix}
BuildRoot:    %{l_buildroot}
BuildPreReq:  OpenPKG, openpkg >= 20060823, gcc
PreReq:       OpenPKG, openpkg >= 20060823
BuildPreReq:  lua
PreReq:       lua
AutoReq:      no
AutoReqProv:  no

%description
    This is the Lua extension package for binding the Unix Socket API.

%track
    prog lua-socket = {
        version   = %{V_socket}
        url       = http://luaforge.net/frs/?group_id=23
        regex     = luasocket-(__VER__)\.tar\.gz
    }
    prog lua-socket:subdir = {
        version   = %{V_subdir}
        url       = http://luaforge.net/frs/?group_id=23
        regex     = download\.php/(\d+)/luasocket-(__VER__)\.tar\.gz
    }

%prep
    %setup -q -n luasocket-%{V_socket}
    %patch -p0

%build
    %{l_make} %{l_mflags} \
        CC="%{l_cc}" \
        PREFIX="%{l_prefix}"

%install
    rm -rf $RPM_BUILD_ROOT
    %{l_shtool} mkdir -f -p -m 755 \
        $RPM_BUILD_ROOT%{l_prefix}/lib/lua/%{V_lua} \
        $RPM_BUILD_ROOT%{l_prefix}/share/lua/doc/socket
    %{l_shtool} install -c -m 644 \
        src/socket.so src/mime.so \
        $RPM_BUILD_ROOT%{l_prefix}/lib/lua/%{V_lua}/
    %{l_shtool} install -c -m 644 \
        doc/* $RPM_BUILD_ROOT%{l_prefix}/share/lua/doc/socket/
    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT \
        %{l_files_std} \
        '%doc %{l_prefix}/share/lua/doc/socket/*'

%files -f files

%clean
    rm -rf $RPM_BUILD_ROOT

