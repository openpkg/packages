##
##  erlang25.spec -- OpenPKG RPM Package Specification
##  Copyright (c) 2000-2026 OpenPKG Project <http://openpkg.org/>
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
%define       V_opkg   25.3
%define       V_real   25.3
%define       V_subdir 25.3

#   package information
Name:         erlang25
Summary:      Erlang Programming Language
URL:          http://www.erlang.org/
Vendor:       Ericsson Computer Science Laboratory
Packager:     OpenPKG Project
Distribution: OpenPKG Community
Class:        PLUS
Group:        Language
License:      Erlang Public License
Version:      %{V_opkg}
Release:      20230826

#   package options
%option       with_jit no

#   list of sources
Source0:      http://www.erlang.org/download/otp_src_%{V_real}.tar.gz
Patch0:       erlang25.patch

#   build information
BuildPreReq:  OpenPKG, openpkg >= 20160101, gcc, gcc::with_cxx = yes, m4
PreReq:       OpenPKG, openpkg >= 20160101
BuildPreReq:  openssl
PreReq:       openssl

%description
    Erlang is a general-purpose programming language and runtime
    environment. Erlang has built-in support for concurrency,
    distribution and fault tolerance. Erlang is used in several large
    telecommunication systems from Ericsson.

%track
    prog erlang25 = {
        version   = %{V_real}
        url       = http://www.erlang.org/download/
        regex     = otp_src_(25\.\d+)\.tar\.gz
    }

%prep
    %setup -q -n otp_src_%{V_subdir}
    %patch -p0

%build
    CC="%{l_cc}" \
    CXX="%{l_cxx}" \
    CFLAGS="%{l_cflags -O}" \
    CXXFLAGS="%{l_cxxflags -O}" \
    CPPFLAGS="-I`pwd`/erts/emulator/pcre -I`pwd`/erts/emulator/beam %{l_cppflags}" \
    LDFLAGS="%{l_ldflags}" \
    JAVAC="false" \
    ./configure \
        --prefix=%{l_prefix} \
        --libdir=%{l_prefix}/lib/erlang25 \
        --with-ssl=%{l_prefix} \
%if "%{with_jit}" == "yes"
        --enable-jit
%else
        --disable-jit
%endif
    %{l_make} %{l_mflags -O}

%install
    %{l_make} %{l_mflags} install INSTALL_PREFIX=$RPM_BUILD_ROOT
    rm -rf $RPM_BUILD_ROOT%{l_prefix}/bin
    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT %{l_files_std}

%files -f files

%clean

