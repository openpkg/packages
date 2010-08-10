##
##  discount.spec -- OpenPKG RPM Package Specification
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
%define       V_discount  1.6.6
%define       V_git       gecf0b01
%define       V_subdir    9dabdb8

#   package information
Name:         discount
Summary:      Markdown/SmartyPants To HTML Translation Library
URL:          http://www.pell.portland.or.us/~orc/Code/discount/
Vendor:       David Loren Parsons
Packager:     OpenPKG Foundation e.V.
Distribution: OpenPKG Community
Class:        EVAL
Group:        Web
License:      BSD
Version:      %{V_discount}
Release:      20100810

#   list of sources
Source0:      http://download.github.com/Orc-discount-v%{V_discount}-0-%{V_git}.tar.gz
Patch0:       discount.patch

#   build information
BuildPreReq:  OpenPKG, openpkg >= 20100101
PreReq:       OpenPKG, openpkg >= 20100101

%description
    Discount is a C library which provides formatting functions
    Markdown/SmartyPants to HTML translations.

%track
    prog discount = {
        version   = %{V_discount}
        url       = http://github.com/Orc/discount/downloads
        regex     = tarball/v(\d+\.\d+\.\d+)
    }

%prep
    %setup -q -n Orc-discount-%{V_subdir}
    %patch -p0

%build
    CC="%{l_cc}" \
    CFLAGS="%{l_cflags -O}" \
    sh configure.sh \
        --prefix=%{l_prefix} \
        --enable-all-features \
        --enable-alpha-list \
        --enable-superscript
    %{l_make} %{l_mflags -O}

%install
    %{l_shtool} mkdir -f -p -m 755 \
        $RPM_BUILD_ROOT%{l_prefix}/bin \
        $RPM_BUILD_ROOT%{l_prefix}/man \
        $RPM_BUILD_ROOT%{l_prefix}/lib \
        $RPM_BUILD_ROOT%{l_prefix}/include
    %{l_make} %{l_mflags} \
        install install.samples install.man \
        DESTDIR=$RPM_BUILD_ROOT \
        BINDIR=%{l_prefix}/bin \
        MANDIR=%{l_prefix}/man \
        LIBDIR=%{l_prefix}/lib \
        INCDIR=%{l_prefix}/include
    strip $RPM_BUILD_ROOT%{l_prefix}/bin/* >/dev/null 2>&1 || true
    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT %{l_files_std}

%files -f files

%clean

