##
##  perl-ssl.spec -- OpenPKG RPM Specification
##  Copyright (c) 2000-2004 The OpenPKG Project <http://www.openpkg.org/>
##  Copyright (c) 2000-2004 Ralf S. Engelschall <rse@engelschall.com>
##  Copyright (c) 2000-2004 Cable & Wireless <http://www.cw.com/>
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

#   versions of individual parts
%define       V_perl              5.8.5
%define       V_net_ssleay        1.25
%define       V_crypt_ssleay      0.51
%define       V_io_socket_ssl     0.96

#   package information
Name:         perl-ssl
Summary:      Perl Modules for use with SSL
URL:          http://www.cpan.org/
Vendor:       Perl Community
Packager:     The OpenPKG Project
Distribution: OpenPKG
Class:        BASE
Group:        Language
License:      GPL/Artistic
Version:      %{V_perl}
Release:      20040720

#   list of sources
Source0:      http://www.cpan.org/modules/by-module/Net/Net_SSLeay.pm-%{V_net_ssleay}.tar.gz
Source1:      http://www.cpan.org/modules/by-module/Crypt/Crypt-SSLeay-%{V_crypt_ssleay}.tar.gz
Source2:      http://www.cpan.org/modules/by-module/IO/IO-Socket-SSL-%{V_io_socket_ssl}.tar.gz

#   build information
Prefix:       %{l_prefix}
BuildRoot:    %{l_buildroot}
BuildPreReq:  OpenPKG, openpkg >= 20040130, perl >= %{V_perl}, perl-openpkg >= %{V_perl}-20040126
PreReq:       OpenPKG, openpkg >= 20040130, perl >= %{V_perl}
BuildPreReq:  openssl
PreReq:       openssl
AutoReq:      no
AutoReqProv:  no

%description
    Various Perl modules for use with SSL/TLS (OpenSSL):
    - Net::SSLeay (%{V_net_ssleay})
    - Crypt::SSLeay (%{V_crypt_ssleay})
    - IO::Socket::SSL (%{V_io_socket_ssl})

%track
    prog perl-ssl:Crypt-SSLeay = {
        version   = %{V_crypt_ssleay}
        url       = http://www.cpan.org/modules/by-module/Crypt/
        regex     = Crypt-SSLeay-(__VER__)\.tar\.gz
    }
    prog perl-ssl:IO-Socket-SSL = {
        version   = %{V_io_socket_ssl}
        url       = http://www.cpan.org/modules/by-module/IO/
        regex     = IO-Socket-SSL-(\d+\.\d\d)\.tar\.gz
    }
    prog perl-ssl:Net-SSLeay = {
        version   = %{V_net_ssleay}
        url       = http://www.cpan.org/modules/by-module/Net/
        regex     = Net_SSLeay.pm-(__VER__)\.tar\.gz
    }

%prep
    %setup -q -c
    %setup -q -T -D -a 1
    %setup -q -T -D -a 2

%build

%install
    rm -rf $RPM_BUILD_ROOT
    %{l_prefix}/bin/perl-openpkg prepare

    %{l_prefix}/bin/perl-openpkg -d %{SOURCE0} \
        --args "%{l_prefix} -- #" \
        configure build install

    ( cd Crypt-SSLeay-%{V_crypt_ssleay}
      %{l_shtool} subst \
          -e 's;^\(my @POSSIBLE_SSL_DIRS = qw(\)[^)]*\().*\)$;\1%{l_prefix}\2;' \
          Makefile.PL
    ) || exit $?
    %{l_prefix}/bin/perl-openpkg -d %{SOURCE1}  configure build install

    %{l_prefix}/bin/perl-openpkg -d %{SOURCE2}  configure build install

    %{l_prefix}/bin/perl-openpkg -F perl-openpkg-files fixate cleanup
    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT %{l_files_std} `cat perl-openpkg-files`

%files -f files

%clean
    rm -rf $RPM_BUILD_ROOT

