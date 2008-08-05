##
##  apache-xslt.spec -- OpenPKG RPM Package Specification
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
%define       V_dist  2008080400
%define       V_opkg  20080804

#   package information
Name:         apache-xslt
Summary:      Apache Extension: XLST Transformation
URL:          http://www.mod-xslt2.com/
Vendor:       Philipp Dunkel, Carlo Contavalli et al.
Packager:     OpenPKG Foundation e.V.
Distribution: OpenPKG Community
Class:        EVAL
Group:        Web
License:      GPL
Version:      %{V_opkg}
Release:      20080805

#   list of sources
Source0:      http://www.mod-xslt2.com/software/archive/%{V_dist}/modxslt-%{V_dist}.tar.gz
Source1:      apache-xslt.conf
Patch0:       apache-xslt.patch

#   build information
Prefix:       %{l_prefix}
BuildRoot:    %{l_buildroot}
BuildPreReq:  OpenPKG, openpkg >= 20060823, make
PreReq:       OpenPKG, openpkg >= 20060823
BuildPreReq:  apache, apr, libxml, libxslt, pcre
PreReq:       apache, apr, libxml, libxslt, pcre
AutoReq:      no
AutoReqProv:  no

%description
    This is the XLST transformation module for the Apache HTTP
    webserver.

%track
    prog apache-xslt = {
        version   = %{V_dist}
        url       = http://www.mod-xslt2.com/software/snapshots.xml
        regex     = modxslt-%{V_dist}\.tar\.gz
    }

%prep
    %setup -q -n modxslt-%{V_dist}
    %patch -p0

%build
    #   build module
    CC="%{l_cc}" \
    CFLAGS="%{l_cflags -O}" \
    CPPFLAGS="%{l_cppflags}" \
    LDFLAGS="%{l_ldflags}" \
    ./configure \
        --prefix=%{l_prefix} \
        --with-sapi=apache2 \
        --with-apxs=%{l_prefix}/sbin/apxs \
        --with-apr-config=%{l_prefix}/bin/apr-1-config \
        --with-apu-config=%{l_prefix}/bin/apu-1-config \
        --with-xml2-config=%{l_prefix}/bin/xml2-config \
        --with-xslt-config=%{l_prefix}/bin/xslt-config \
        --with-pcre-config=%{l_prefix}/bin/pcre-config \
        --enable-extensions \
        --enable-xinclude \
        --enable-fallback-wraparound \
        --enable-exslt \
        --disable-thread
    %{l_make} %{l_mflags}

%install
    #   install module
    rm -rf $RPM_BUILD_ROOT
    %{l_shtool} mkdir -f -p -m 755 \
        $RPM_BUILD_ROOT%{l_prefix}/bin \
        $RPM_BUILD_ROOT%{l_prefix}/etc/apache/apache.d \
        $RPM_BUILD_ROOT%{l_prefix}/libexec/apache
    %{l_shtool} install -c -m 755 \
        utils/modxslt-parse \
        $RPM_BUILD_ROOT%{l_prefix}/bin/modxslt-parse
    %{l_shtool} install -c -m 755 \
        sapi/apache2/.libs/mod_xslt.so \
        $RPM_BUILD_ROOT%{l_prefix}/libexec/apache/mod_xslt.so
    %{l_shtool} install -c -m 644 %{l_value -s -a} \
        %{SOURCE apache-xslt.conf} \
        $RPM_BUILD_ROOT%{l_prefix}/etc/apache/apache.d/

    #   determine installation files
    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT \
        %{l_files_std} \
        '%config %{l_prefix}/etc/apache/apache.d/apache-xslt.conf'

%files -f files

%clean
    rm -rf $RPM_BUILD_ROOT

%post
    #   after upgrade, restart service
    [ $1 -eq 2 ] || exit 0
    eval `%{l_rc} apache status 2>/dev/null`
    [ ".$apache_active" = .yes ] && %{l_rc} apache restart
    exit 0

