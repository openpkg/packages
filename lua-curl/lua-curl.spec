##
##  lua-curl.spec -- OpenPKG RPM Package Specification
##  Copyright (c) 2000-2010 OpenPKG Foundation e.V. <http://openpkg.net/>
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
%define       V_curl   0.3.0
%define       V_subdir 3788

#   package information
Name:         lua-curl
Summary:      Lua Extension: cURL Bindings
URL:          http://luaforge.net/projects/luacurl/
Vendor:       Diego Nehab
Packager:     OpenPKG Foundation e.V.
Distribution: OpenPKG Community
Class:        EVAL
Group:        Language
License:      MIT
Version:      %{V_curl}
Release:      20100208

#   list of sources
Source0:      http://luaforge.net/frs/download.php/%{V_subdir}/lua-curl_%{V_curl}.orig.tar.gz
Patch0:       lua-curl.patch

#   build information
Prefix:       %{l_prefix}
BuildRoot:    %{l_buildroot}
BuildPreReq:  OpenPKG, openpkg >= 20060823, gcc
PreReq:       OpenPKG, openpkg >= 20060823
BuildPreReq:  lua, curl
PreReq:       lua, curl
AutoReq:      no
AutoReqProv:  no

%description
    This is the Lua extension package for binding to the cURL library.

%track
    prog lua-curl = {
        version   = %{V_curl}
        url       = http://luaforge.net/frs/?group_id=117
        regex     = luacurl-(__VER__)\.tar\.gz
    }
    prog lua-curl:subdir = {
        version   = %{V_subdir}
        url       = http://luaforge.net/frs/?group_id=117
        regex     = download\.php/(\d+)/luacurl-(__VER__)\.tar\.gz
    }

%prep
    %setup -q -n lua-curl-%{V_curl}
    %patch -p0

%build
    %{l_make} %{l_mflags} \
        CC="%{l_cc}" \
        PREFIX="%{l_prefix}"

%install
    rm -rf $RPM_BUILD_ROOT
    %{l_shtool} mkdir -f -p -m 755 \
        $RPM_BUILD_ROOT%{l_prefix}/lib/lua/%{V_lua} \
        $RPM_BUILD_ROOT%{l_prefix}/share/lua/doc/curl
    %{l_shtool} install -c -m 644 \
        curl.so $RPM_BUILD_ROOT%{l_prefix}/lib/lua/%{V_lua}/
    %{l_shtool} install -c -m 644 \
        doc/* $RPM_BUILD_ROOT%{l_prefix}/share/lua/doc/curl/
    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT \
        %{l_files_std} \
        '%doc %{l_prefix}/share/lua/doc/curl/*'

%files -f files

%clean
    rm -rf $RPM_BUILD_ROOT

