##
##  lua-regex.spec -- OpenPKG RPM Package Specification
##  Copyright (c) 2000-2008 OpenPKG Foundation e.V. <http://openpkg.net/>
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
%define       V_rexlib 2.4.0
%define       V_subdir 3599

#   package information
Name:         lua-regex
Summary:      Lua Extension: Regular Expressions
URL:          http://lrexlib.luaforge.net/
Vendor:       Reuben Thomas, Shmuel Zeigerman
Packager:     OpenPKG Foundation e.V.
Distribution: OpenPKG Community
Class:        EVAL
Group:        Language
License:      MIT
Version:      %{V_rexlib}
Release:      20080805

#   list of sources
Source0:      http://luaforge.net/frs/download.php/%{V_subdir}/lrexlib-%{V_rexlib}.zip

#   build information
Prefix:       %{l_prefix}
BuildRoot:    %{l_buildroot}
BuildPreReq:  OpenPKG, openpkg >= 20060823, infozip, gcc
PreReq:       OpenPKG, openpkg >= 20060823
BuildPreReq:  lua, pcre
PreReq:       lua, pcre
AutoReq:      no
AutoReqProv:  no

%description
    This is the Lua extension package for text processing with POSIX and
    PCRE based regular expressions.

%track
    prog lua-regex = {
        version   = %{V_rexlib}
        url       = http://luaforge.net/frs/?group_id=63
        regex     = lrexlib-(__VER__)\.zip
    }
    prog lua-regex:subdir = {
        version   = %{V_subdir}
        url       = http://luaforge.net/frs/?group_id=63
        regex     = download\.php/(\d+)/lrexlib-(__VER__)\.zip
    }

%prep
    %setup -q -T -c
    unzip -q -x %{SOURCE0}

%build
    (   cd lrexlib-*/src/pcre
        %{l_make} %{l_mflags} -f rex_pcre.mak \
            CC="%{l_cc} %{l_cflags -O}" \
            INC_LUA="%{l_cppflags lua .}" \
            LIB_LUA="%{l_ldflags} -llua"
    ) || exit $?
    (   cd lrexlib-*/src/posix
        %{l_make} %{l_mflags} -f rex_posix.mak \
            CC="%{l_cc} %{l_cflags -O}" \
            INC_LUA="%{l_cppflags lua .}" \
            LIB_LUA="%{l_ldflags} -llua"
    ) || exit $?

%install
    rm -rf $RPM_BUILD_ROOT
    %{l_shtool} mkdir -f -p -m 755 \
        $RPM_BUILD_ROOT%{l_prefix}/lib/lua/%{V_lua} \
        $RPM_BUILD_ROOT%{l_prefix}/share/lua/doc/regex
    %{l_shtool} install -c -m 644 \
        lrexlib-*/src/pcre/rex_pcre.so.* $RPM_BUILD_ROOT%{l_prefix}/lib/lua/%{V_lua}/rex_pcre.so
    %{l_shtool} install -c -m 644 \
        lrexlib-*/src/posix/rex_posix.so.* $RPM_BUILD_ROOT%{l_prefix}/lib/lua/%{V_lua}/rex_posix.so
    %{l_shtool} install -c -m 644 \
        lrexlib-*/doc/* $RPM_BUILD_ROOT%{l_prefix}/share/lua/doc/regex/
    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT \
        %{l_files_std} \
        '%doc %{l_prefix}/share/lua/doc/regex/*'

%files -f files

%clean
    rm -rf $RPM_BUILD_ROOT

