##
##  neko.spec -- OpenPKG RPM Package Specification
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

#   package information
Name:         neko
Summary:      Neko Programming Language and Virtual Machine
URL:          http://nekovm.org/
Vendor:       Motion Twin
Packager:     OpenPKG Foundation e.V.
Distribution: OpenPKG Community
Class:        EVAL
Group:        Language
License:      LGPL
Version:      1.7.0
Release:      20080530

#   list of sources
Source0:      http://nekovm.org/_media/neko-%{version}.tar.gz
Source1:      neko.sh
Patch0:       neko.patch

#   build information
Prefix:       %{l_prefix}
BuildRoot:    %{l_buildroot}
BuildPreReq:  OpenPKG, openpkg >= 20060823, gcc
PreReq:       OpenPKG, openpkg >= 20060823
BuildPreReq:  gc, zlib, pcre
PreReq:       gc, zlib, pcre
AutoReq:      no
AutoReqProv:  no

%description
    Neko is a high-level dynamically typed programming language
    which can also be used as an embedded scripting language. It has
    been designed to provide a common runtime for several different
    languages. Neko has a compiler and virtual machine. The virtual
    machine is both very lightweight and extremely well optimised so
    that it can run very quickly. The VM can be easily embedded into any
    application and your libraries are directly accessable using the C
    foreign function interface.

%track
    prog neko = {
        version   = %{version}
        url       = http://nekovm.org/download
        regex     = neko-(__VER__)\.tar\.gz
    }

%prep
    %setup -q
    %patch -p0

%build
    %{l_shtool} subst %{l_value -s -a} \
        src/tools/install.neko
    %{l_make} %{l_mflags} \
        INSTALL_PREFIX=%{l_prefix} \
        CC="%{l_cc}" \
        CFLAGS="%{l_cflags -O} %{l_cppflags} -fPIC -Ivm -DNEKO_NO_THREADS" \
        EXTFLAGS="%{l_cppflags} %{l_ldflags} -pthread" \
        MAKESO="\$(CC) -shared" \
        LIBNEKO_LIBS="%{l_ldflags} -lgc -lm" \
        NEKOVM_FLAGS="-Lbin -lneko \$(LIBNEKO_LIBS)"

%install
    rm -rf $RPM_BUILD_ROOT
    %{l_shtool} mkdir -f -p -m 755 \
        $RPM_BUILD_ROOT%{l_prefix}/bin \
        $RPM_BUILD_ROOT%{l_prefix}/libexec/neko \
        $RPM_BUILD_ROOT%{l_prefix}/lib/neko \
        $RPM_BUILD_ROOT%{l_prefix}/include \
        $RPM_BUILD_ROOT%{l_prefix}/lib
    for tool in neko nekoc nekoml nekotools; do
        %{l_shtool} install -c -m 755 %{l_value -s -a} \
            -e "s;@tool@;$tool;" \
            %{SOURCE neko.sh} $RPM_BUILD_ROOT%{l_prefix}/bin/$tool
    done
    %{l_shtool} install -c -m 755 \
        bin/neko bin/nekoc bin/nekoml bin/nekotools \
        $RPM_BUILD_ROOT%{l_prefix}/libexec/neko/
    %{l_shtool} install -c -m 644 \
        bin/*.ndll $RPM_BUILD_ROOT%{l_prefix}/lib/neko/
    %{l_shtool} install -c -m 644 \
        vm/neko*.h $RPM_BUILD_ROOT%{l_prefix}/include/
    %{l_shtool} install -c -m 644 \
        bin/libneko* $RPM_BUILD_ROOT%{l_prefix}/lib/neko/
    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT %{l_files_std}

%files -f files

%clean
    rm -rf $RPM_BUILD_ROOT

