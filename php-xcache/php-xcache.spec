##
##  php-xcache.spec -- OpenPKG RPM Package Specification
##  Copyright (c) 2000-2015 OpenPKG Foundation e.V. <http://openpkg.net/>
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
%define       V_opkg 3.2.0
%define       V_dist 3.2.0

#   package information
Name:         php-xcache
Summary:      PHP/Zend Cache
URL:          http://xcache.lighttpd.net/
Vendor:       mOo
Packager:     OpenPKG Foundation e.V.
Distribution: OpenPKG Community
Class:        PLUS
Group:        Language
License:      PHP
Version:      %{V_opkg}
Release:      20151016

#   package options
%option       with_apache  yes
%option       with_fpm     yes

#   list of sources
Source0:      http://xcache.lighttpd.net/pub/Releases/%{V_dist}/xcache-%{V_dist}.tar.gz
Source1:      php-xcache.ini

#   build information
BuildPreReq:  OpenPKG, openpkg >= 20100101, libtool, autoconf, automake
PreReq:       OpenPKG, openpkg >= 20100101
BuildPreReq:  php
PreReq:       php
%if "%{with_apache}" == "yes"
PreReq:       apache, apache-php
%endif
%if "%{with_fpm}" == "yes"
PreReq:       php-fpm
%endif

%description
    XCache is a PHP/Zend opcode cache. It optimizes performance by
    removing the compilation time of PHP scripts by caching the compiled
    state of PHP scripts into RAM and uses the compiled version straight
    from the RAM. This will increase the rate of page generation time by
    up to 5 times.

%track
    prog php-xcache = {
        version   = %{V_dist}
        url       = http://xcache.lighttpd.net/wiki/ReleaseArchive
        regex     = XCache\s+(\d+(\.\d+)+)
    }

%prep
    %setup -q -n xcache-%{V_dist}

%build
    #   configure module
    %{l_prefix}/bin/phpize
    CC="%{l_cc}" \
    CFLAGS="%{l_cflags -O}" \
    CPPFLAGS="%{l_cppflags}" \
    LDFLAGS="%{l_ldflags}" \
    GREP="grep" \
    ./configure \
        --prefix=%{l_prefix} \
        --with-php-config=%{l_prefix}/bin/php-config \
        --enable-xcache \
        --enable-shared \
        --disable-static

    #   build module
    %{l_make} %{l_mflags}

%install
    #   create installation hierarchy
    %{l_shtool} mkdir -f -p -m 755 \
        $RPM_BUILD_ROOT%{l_prefix}/bin \
        $RPM_BUILD_ROOT%{l_prefix}/libexec/php-xcache \
        $RPM_BUILD_ROOT%{l_prefix}/share/php-xcache

    #   install module
    %{l_shtool} install -c -m 755 \
        .libs/xcache.so $RPM_BUILD_ROOT%{l_prefix}/libexec/php-xcache/

    #   install PHP configuration
    %{l_shtool} install -c -m 644 %{l_value -s -a} \
        %{SOURCE php-xcache.ini} $RPM_BUILD_ROOT%{l_prefix}/share/php-xcache/

    #   determine installation files
    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT %{l_files_std}

%files -f files

%clean

%post
    if [ ".$1" = .1 ]; then
        #   add hook to PHP configuration
        phpini="$RPM_INSTALL_PREFIX/etc/php/php.ini"
        if [ -f $phpini ]; then
            cat $RPM_INSTALL_PREFIX/share/php-xcache/php-xcache.ini |\
            $RPM_INSTALL_PREFIX/lib/openpkg/rpmtool config \
                -a -i "$RPM_INSTALL_PREFIX:php-xcache" -p ";" $phpini
        fi
%if "%{with_apache}" == "yes"
        #   add hook to Apache/PHP configuration
        phpini="$RPM_INSTALL_PREFIX/etc/apache/apache-php.ini"
        if [ -f $phpini ]; then
            cat $RPM_INSTALL_PREFIX/share/php-xcache/php-xcache.ini |\
            $RPM_INSTALL_PREFIX/lib/openpkg/rpmtool config \
                -a -i "$RPM_INSTALL_PREFIX:php-xcache" -p ";" $phpini
        fi
%endif
%if "%{with_fpm}" == "yes"
        #   add hook to PHP-FPM configuration
        phpini="$RPM_INSTALL_PREFIX/etc/php-fpm/php-fpm.ini"
        if [ -f $phpini ]; then
            cat $RPM_INSTALL_PREFIX/share/php-xcache/php-xcache.ini |\
            $RPM_INSTALL_PREFIX/lib/openpkg/rpmtool config \
                -a -i "$RPM_INSTALL_PREFIX:php-xcache" -p ";" $phpini
        fi
%endif
    fi

%postun
    if [ ".$1" = .0 ]; then
        #   remove hook from PHP configuration
        phpini="$RPM_INSTALL_PREFIX/etc/php/php.ini"
        if [ -f $phpini ]; then
            $RPM_INSTALL_PREFIX/lib/openpkg/rpmtool config \
                -r -i "$RPM_INSTALL_PREFIX:php-xcache" -p ";" $phpini
        fi
%if "%{with_apache}" == "yes"
        #   remove hook from Apache/PHP configuration
        phpini="$RPM_INSTALL_PREFIX/etc/apache/apache-php.ini"
        if [ -f $phpini ]; then
            $RPM_INSTALL_PREFIX/lib/openpkg/rpmtool config \
                -r -i "$RPM_INSTALL_PREFIX:php-xcache" -p ";" $phpini
        fi
%endif
%if "%{with_fpm}" == "yes"
        #   remove hook from Apache/PHP configuration
        phpini="$RPM_INSTALL_PREFIX/etc/php-fpm/php-fpm.ini"
        if [ -f $phpini ]; then
            $RPM_INSTALL_PREFIX/lib/openpkg/rpmtool config \
                -r -i "$RPM_INSTALL_PREFIX:php-xcache" -p ";" $phpini
        fi
%endif
    fi

