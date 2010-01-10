##
##  haxe.spec -- OpenPKG RPM Package Specification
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
%define       V_release  2.05
%define       V_snapshot 20100110

#   package information
Name:         haxe
Summary:      Haxe Programming Language
URL:          http://haxe.org/
Vendor:       Nicolas Cannasse, Motion Twin
Packager:     OpenPKG Foundation e.V.
Distribution: OpenPKG Community
Class:        EVAL
Group:        Language
License:      GPL/BSD
Version:      %{V_release}.%{V_snapshot}
Release:      20100110

#   list of sources
Source0:      http://download.openpkg.org/components/versioned/haxe/haxe-%{V_snapshot}.tar.bz2
Source1:      haxe.sh
Source2:      haxe.vim
Patch0:       haxe.patch

#   build information
Prefix:       %{l_prefix}
BuildRoot:    %{l_buildroot}
BuildPreReq:  OpenPKG, openpkg >= 20060823, ocaml
PreReq:       OpenPKG, openpkg >= 20060823
AutoReq:      no
AutoReqProv:  no

%description
    haXe (pronounced as hex) is a multi-platform programming language,
    which can be compiled to Javascript, Flash, NekoVM and PHP.

%track
    prog haxe = {
        version   = %{V_release}
        url       = http://haxe.org/download
        regex     = haxe-(__VER__)-linux\.tar\.gz
    }

%prep
    %setup -q -n haxe
    %patch -p0

%build
    %{l_shtool} subst \
        -e 's%"/usr/lib/libz.dylib".*"/lib/libz.so.1"%"%{l_prefix}/lib/libz.a"%' \
        haxe/doc/install.ml
    %{l_prefix}/bin/ocaml haxe/doc/install.ml

%install
    rm -rf $RPM_BUILD_ROOT
    %{l_shtool} mkdir -f -p -m 755 \
        $RPM_BUILD_ROOT%{l_prefix}/bin \
        $RPM_BUILD_ROOT%{l_prefix}/libexec/haxe \
        $RPM_BUILD_ROOT%{l_prefix}/lib/haxe \
        $RPM_BUILD_ROOT%{l_prefix}/share/vim/syntax
    %{l_shtool} install -c -m 755 %{l_value -s -a} \
        %{SOURCE haxe.sh} $RPM_BUILD_ROOT%{l_prefix}/bin/haxe
    %{l_shtool} install -c -s -m 755 \
        bin/haxe $RPM_BUILD_ROOT%{l_prefix}/libexec/haxe/
    find haxe/std -name CVS -type d -print | xargs rm -rf
    cp -rp haxe/std/* $RPM_BUILD_ROOT%{l_prefix}/lib/haxe/
    %{l_shtool} install -c -m 644 \
        %{SOURCE haxe.vim} $RPM_BUILD_ROOT%{l_prefix}/share/vim/syntax/
    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT %{l_files_std}

%files -f files

%clean
    rm -rf $RPM_BUILD_ROOT

