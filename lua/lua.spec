##
##  lua.spec -- OpenPKG RPM Specification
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
Name:         lua
Summary:      LUA Programming Language
URL:          http://www.lua.org/
Vendor:       Tecgraf
Packager:     The OpenPKG Project
Distribution: OpenPKG
Class:        PLUS
Group:        Language
License:      MIT
Version:      5.0.2
Release:      20040304

#   list of sources
Source0:      http://www.lua.org/ftp/lua-%{version}.tar.gz

#   build information
Prefix:       %{l_prefix}
BuildRoot:    %{l_buildroot}
BuildPreReq:  OpenPKG, openpkg >= 20040130, gcc, make
PreReq:       OpenPKG, openpkg >= 20040130
AutoReq:      no
AutoReqProv:  no

%description
   Lua is a powerful light-weight programming language designed
   for extending applications. Lua is also frequently used as a
   general-purpose, stand-alone language. Lua is free software. Lua
   combines simple procedural syntax with powerful data description
   constructs based on associative arrays and extensible semantics. Lua
   is dynamically typed, interpreted from bytecodes, and has automatic
   memory management with garbage collection, making it ideal for
   configuration, scripting, and rapid prototyping.

%track
    prog lua = {
        version   = %{version}
        url       = http://www.lua.org/ftp/
        regex     = lua-(__VER__)\.tar\.gz
    }

%prep
    %setup -q

%build
    ( echo "CC=%{l_cc}"
      echo "MYCFLAGS=%{l_cflags -O}"
      echo "INSTALL_ROOT=%{l_prefix}"
      echo "INSTALL_INC=\$(INSTALL_ROOT)/include/lua"
      echo "POPEN=-DUSE_POPEN=1"
      echo "LOADLIB=-DUSE_DLOPEN=1"
      case "%{l_platform -t}" in
          *-linux* ) echo "DLLIB=-ldl" ;;
      esac
    ) >>config
    %{l_make} %{l_mflags -O}

%install
    rm -rf $RPM_BUILD_ROOT
    %{l_make} %{l_mflags} install INSTALL_ROOT=$RPM_BUILD_ROOT%{l_prefix}
    strip $RPM_BUILD_ROOT%{l_prefix}/bin/* >/dev/null 2>&1 || true
    %{l_shtool} mkdir -f -p -m 755 \
        $RPM_BUILD_ROOT%{l_prefix}/share/lua
    %{l_shtool} install -c -m 644 \
        doc/manual.html $RPM_BUILD_ROOT%{l_prefix}/share/lua/
    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT %{l_files_std}

%files -f files

%clean
    rm -rf $RPM_BUILD_ROOT

