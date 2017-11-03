##
##  apache-brotli.spec -- OpenPKG RPM Package Specification
##  Copyright (c) 2000-2017 OpenPKG Foundation e.V. <http://openpkg.net/>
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
%define       V_base  0.4.0
%define       V_snap  20171103

#   package information
Name:         apache-brotli
Summary:      Apache Extension: Brotli Compression
URL:          https://github.com/kjdev/apache-mod-brotli
Vendor:       kjdev
Packager:     OpenPKG Foundation e.V.
Distribution: OpenPKG Community
Class:        EVAL
Group:        Web
License:      Apache
Version:      %{V_base}.%{V_snap}
Release:      20171103

#   list of sources
Source0:      http://download.openpkg.org/components/versioned/apache-brotli/apache-brotli-%{V_snap}.tar.xz
Source1:      apache-brotli.conf

#   build information
BuildPreReq:  OpenPKG, openpkg >= 20160101, apache, autoconf, libtool, make, pkgconfig
PreReq:       OpenPKG, openpkg >= 20160101, apache

%description
    This is the Brotli compression extension module for the Apache HTTP webserver.

%track
    prog apache-brotli:base = {
        version   = %{V_base}
        url       = https://github.com/kjdev/apache-mod-brotli/releases
        regex     = v(__VER__)\.tar\.gz
    }
    prog apache-brotli:snap = {
        version   = %{V_snap}
        url       = http://download.openpkg.org/components/versioned/apache-brotli/
        regex     = apache-brotli-(__VER__)\.tar\.xz
    }

%prep
    %setup -q -n apache-brotli

%build
    %{l_bash} ./autogen.sh
    CC="%{l_cc}" \
    CFLAGS="%{l_cflags -O}" \
    CPPFLAGS="%{l_cppflags}" \
    LDFLAGS="%{l_ldflags}" \
    ./configure \
        --prefix=%{l_prefix} \
        --with-apxs=%{l_prefix}/sbin
    %{l_make} %{l_mflags -O}

%install
    #   install module
    %{l_shtool} mkdir -f -p -m 755 \
        $RPM_BUILD_ROOT%{l_prefix}/etc/apache/apache.d \
        $RPM_BUILD_ROOT%{l_prefix}/libexec/apache
    %{l_shtool} install -c -m 755 \
        .libs/mod_brotli.so \
        $RPM_BUILD_ROOT%{l_prefix}/libexec/apache/mod_brotli.so
    %{l_shtool} install -c -m 755 %{l_value -s -a} \
        %{SOURCE apache-brotli.conf} \
        $RPM_BUILD_ROOT%{l_prefix}/etc/apache/apache.d/

    #   determine installation files
    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT \
        %{l_files_std} \
        '%config %{l_prefix}/etc/apache/apache.d/apache-brotli.conf'

%files -f files

%clean

%post
    #   after upgrade, restart service
    [ $1 -eq 2 ] || exit 0
    eval `%{l_rc} apache status 2>/dev/null`
    [ ".$apache_active" = .yes ] && %{l_rc} apache restart
    exit 0

