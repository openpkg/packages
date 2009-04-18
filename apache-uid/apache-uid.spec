##
##  apache-uid.spec -- OpenPKG RPM Package Specification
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

#   package information
Name:         apache-uid
Summary:      Apache Extension: User Tracking
URL:          http://www.lexa.ru/programs/mod-uid-eng.html
Vendor:       Alex Tutubalin
Packager:     OpenPKG Foundation e.V.
Distribution: OpenPKG Community
Class:        EVAL
Group:        Web
License:      Apache
Version:      1.1.0
Release:      20090412

#   list of sources
Source0:      ftp://ftp.lexa.ru/pub/apache-rus/contrib/mod_uid-%{version}.tar.gz
Source1:      apache-uid.conf

#   build information
Prefix:       %{l_prefix}
BuildRoot:    %{l_buildroot}
BuildPreReq:  OpenPKG, openpkg >= 20060823, apache, autoconf, libtool, make, pkgconfig
PreReq:       OpenPKG, openpkg >= 20060823, apache
BuildPreReq:  libopkele, sqlite, pcre, curl, tidy
PreReq:       libopkele, sqlite, pcre, curl, tidy
AutoReq:      no
AutoReqProv:  no

%description
    This is the OpenID extension module for the Apache HTTP webserver.

%track
    prog apache-uid = {
        version   = %{version}
        url       = http://trac.butterfat.net/public/mod_auth_uid/wiki/Releases
        regex     = mod_auth_uid-(__VER__)\.tar\.gz
    }

%prep
    %setup -q -n mod_uid-%{version}

%build
    #   build module
    %{l_prefix}/sbin/apxs -c mod_uid2.c

%install
    #   install module
    %{l_shtool} mkdir -f -p -m 755 \
        $RPM_BUILD_ROOT%{l_prefix}/etc/apache/apache.d \
        $RPM_BUILD_ROOT%{l_prefix}/libexec/apache
    %{l_shtool} install -c -m 755 \
        .libs/mod_uid2.so \
        $RPM_BUILD_ROOT%{l_prefix}/libexec/apache/mod_uid2.so
    %{l_shtool} install -c -m 644 %{l_value -s -a} \
        %{SOURCE apache-uid.conf} \
        $RPM_BUILD_ROOT%{l_prefix}/etc/apache/apache.d/

    #   determine installation files
    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT \
        %{l_files_std} \
        '%config %{l_prefix}/etc/apache/apache.d/apache-uid.conf'

%files -f files

%clean
    rm -rf $RPM_BUILD_ROOT

%post
    #   after upgrade, restart service
    [ $1 -eq 2 ] || exit 0
    eval `%{l_rc} apache status 2>/dev/null`
    [ ".$apache_active" = .yes ] && %{l_rc} apache restart
    exit 0

