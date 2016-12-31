##
##  php-imagemagick.spec -- OpenPKG RPM Package Specification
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
%define       V_opkg   1.0.9.2
%define       V_dist   1.0.9-2
%define       V_subdir 1.0.9

#   package information
Name:         php-imagemagick
Summary:      Imagemagick Magicwand API for PHP
URL:          http://www.magickwand.org/
Vendor:       Ouinnel Magnus Watson
Packager:     OpenPKG Foundation e.V.
Distribution: OpenPKG Community
Class:        EVAL
Group:        Language
License:      PHP
Version:      %{V_opkg}
Release:      20160306

#   package options
%option       with_apache  yes

#   list of sources
Source0:      http://www.magickwand.org/download/php/MagickWandForPHP-%{V_dist}.tar.bz2
Source1:      php-imagemagick.ini

#   build information
BuildPreReq:  OpenPKG, openpkg >= 20160101, libtool, autoconf, automake
PreReq:       OpenPKG, openpkg >= 20160101
BuildPreReq:  php, imagemagick
PreReq:       php, imagemagick
%if "%{with_apache}" == "yes"
PreReq:       apache, apache-php
%endif

%description
    This PHP native extension module enables PHP access to the
    ImageMagick MagickWand API for manipulating images.

%track
    prog php-imagemagick = {
        version   = %{V_dist}
        url       = http://www.magickwand.org/download/php/
        regex     = MagickWandForPHP-(\d+(\.\d+)+-\d+)\.tar\.bz2
    }

%prep
    %setup -q -n MagickWandForPHP-%{V_subdir}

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
        --with-magickwand=%{l_prefix} \
        --enable-imagemagick \
        --enable-shared \
        --disable-static

    #   build module
    %{l_make} %{l_mflags -O}

%install
    #   create installation hierarchy
    %{l_shtool} mkdir -f -p -m 755 \
        $RPM_BUILD_ROOT%{l_prefix}/bin \
        $RPM_BUILD_ROOT%{l_prefix}/libexec/php-imagemagick \
        $RPM_BUILD_ROOT%{l_prefix}/share/php-imagemagick

    #   install module
    %{l_shtool} install -c -m 755 \
        modules/magickwand.so $RPM_BUILD_ROOT%{l_prefix}/libexec/php-imagemagick/

    #   install PHP configuration
    %{l_shtool} install -c -m 644 %{l_value -s -a} \
        %{SOURCE php-imagemagick.ini} $RPM_BUILD_ROOT%{l_prefix}/share/php-imagemagick/

    #   determine installation files
    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT %{l_files_std}

%files -f files

%clean

%post
    if [ ".$1" = .1 ]; then
        #   add hook to PHP configuration
        phpini="$RPM_INSTALL_PREFIX/etc/php/php.ini"
        if [ -f $phpini ]; then
            cat $RPM_INSTALL_PREFIX/share/php-imagemagick/php-imagemagick.ini |\
            $RPM_INSTALL_PREFIX/lib/openpkg/rpmtool config \
                -a -i "$RPM_INSTALL_PREFIX:php-imagemagick" -p ";" $phpini
        fi
%if "%{with_apache}" == "yes"
        #   add hook to Apache/PHP configuration
        phpini="$RPM_INSTALL_PREFIX/etc/apache/apache-php.ini"
        if [ -f $phpini ]; then
            cat $RPM_INSTALL_PREFIX/share/php-imagemagick/php-imagemagick.ini |\
            $RPM_INSTALL_PREFIX/lib/openpkg/rpmtool config \
                -a -i "$RPM_INSTALL_PREFIX:php-imagemagick" -p ";" $phpini
        fi
%endif
    fi

%postun
    if [ ".$1" = .0 ]; then
        #   remove hook from PHP configuration
        phpini="$RPM_INSTALL_PREFIX/etc/php/php.ini"
        if [ -f $phpini ]; then
            $RPM_INSTALL_PREFIX/lib/openpkg/rpmtool config \
                -r -i "$RPM_INSTALL_PREFIX:php-imagemagick" -p ";" $phpini
        fi
%if "%{with_apache}" == "yes"
        #   remove hook from Apache/PHP configuration
        phpini="$RPM_INSTALL_PREFIX/etc/apache/apache-php.ini"
        if [ -f $phpini ]; then
            $RPM_INSTALL_PREFIX/lib/openpkg/rpmtool config \
                -r -i "$RPM_INSTALL_PREFIX:php-imagemagick" -p ";" $phpini
        fi
%endif
    fi

