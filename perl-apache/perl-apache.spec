##
##  perl-apache.spec -- OpenPKG RPM Specification
##  Copyright (c) 2000-2003 The OpenPKG Project <http://www.openpkg.org/>
##  Copyright (c) 2000-2003 Ralf S. Engelschall <rse@engelschall.com>
##  Copyright (c) 2000-2003 Cable & Wireless <http://www.cw.com/>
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
%define       V_apache_authcookie        3.04
%define       V_apache_authcookiedbi     1.19
%define       V_apache_admin_config      0.91
%define       V_apache_dbi               0.91
%define       V_apache_filter            1.022
%define       V_apache_htpasswd          1.5.5
%define       V_apache_proxyrewrite      0.17
%define       V_apache_ssi               2.17
%define       V_apache_session           1.54
%define       V_apache_session_lazy      0.05
%define       V_apache_session_sqlite    0.21
%define       V_apache_session_sharedmem 0.41
%define       V_apache_tempfile          0.05
%define       V_apache_db                0.06

#   package information
Name:         perl-apache
Summary:      Perl Modules for use with Apache/mod_perl
URL:          http://www.cpan.org/
Vendor:       Perl Community
Packager:     The OpenPKG Project
Distribution: OpenPKG [EVAL]
Group:        Language
License:      GPL/Artistic
Version:      20030711
Release:      20030711

#   package options
#   FIMXE: rse: alternative *brain-dead* behavior in Apache-AuthCookie's login
#   FIXME: rse: sub-routine. This options is only provided as a temporary fix!
%option       with_authcookie_alt   no

#   list of sources
Source0:      http://www.cpan.org/modules/by-module/Apache/Apache-AuthCookie-%{V_apache_authcookie}.tar.gz
Source1:      http://www.cpan.org/modules/by-module/Apache/Apache-AuthCookieDBI-%{V_apache_authcookiedbi}.tar.gz
Source2:      http://www.cpan.org/modules/by-module/Apache/Apache-Admin-Config-%{V_apache_admin_config}.tar.gz
Source3:      http://www.cpan.org/modules/by-module/Apache/Apache-DBI-%{V_apache_dbi}.tar.gz
Source4:      http://www.cpan.org/modules/by-module/Apache/Apache-Filter-%{V_apache_filter}.tar.gz
Source5:      http://www.cpan.org/modules/by-module/Apache/Apache-Htpasswd-%{V_apache_htpasswd}.tar.gz
Source6:      http://www.cpan.org/modules/by-module/Apache/Apache-ProxyRewrite-%{V_apache_proxyrewrite}.tar.gz
Source7:      http://www.cpan.org/modules/by-module/Apache/Apache-SSI-%{V_apache_ssi}.tar.gz
Source8:      http://www.cpan.org/modules/by-module/Apache/Apache-Session-%{V_apache_session}.tar.gz
Source9:      http://www.cpan.org/modules/by-module/Apache/Apache-Session-Lazy-%{V_apache_session_lazy}.tar.gz
Source10:     http://www.cpan.org/modules/by-module/Apache/Apache-Session-SQLite-%{V_apache_session_sqlite}.tar.gz
Source11:     http://www.cpan.org/modules/by-module/Apache/Apache-Session-SharedMem-%{V_apache_session_sharedmem}.tar.gz
Source12:     http://www.cpan.org/modules/by-module/Apache/Apache-TempFile-%{V_apache_tempfile}.tar.gz
Source13:     http://www.cpan.org/modules/by-module/Apache/Apache-DB-%{V_apache_db}.tar.gz
Patch0:       Apache-AuthCookie.patch
Patch1:       Apache-Session-Lazy.patch

#   build information
Prefix:       %{l_prefix}
BuildRoot:    %{l_buildroot}
BuildPreReq:  OpenPKG, openpkg >= 20020206, perl, perl-openpkg, apache::with_mod_perl == yes
PreReq:       OpenPKG, openpkg >= 20020206, perl, perl-openpkg, apache::with_mod_perl == yes
AutoReq:      no
AutoReqProv:  no

%description
    Perl modules for general utility usage:
    - Apache::AuthCookie (%{V_apache_authcookie})
    - Apache::AuthCookieDBI (%{V_apache_authcookiedbi})
    - Apache::Admin::Config (%{V_apache_admin_config})
    - Apache::DBI (%{V_apache_dbi})
    - Apache::Filter (%{V_apache_filter})
    - Apache::Htpasswd (%{V_apache_htpasswd})
    - Apache::ProxyRewrite (%{V_apache_proxyrewrite})
    - Apache::SSI (%{V_apache_ssi})
    - Apache::Session (%{V_apache_session})
    - Apache::Session::Lazy (%{V_apache_session_lazy})
    - Apache::Session::SQLite (%{V_apache_session_sqlite})
    - Apache::Session::SharedMem (%{V_apache_session_sharedmem})
    - Apache::TempFile (%{V_apache_tempfile})
    - Apache::DB (%{V_apache_db})

%prep
    %setup0  -q -c
    %setup1  -q -T -D -a 1
    %setup2  -q -T -D -a 2
    %setup3  -q -T -D -a 3
    %setup4  -q -T -D -a 4
    %setup5  -q -T -D -a 5
    %setup6  -q -T -D -a 6
    %setup7  -q -T -D -a 7
    %setup8  -q -T -D -a 8
    %setup9  -q -T -D -a 9
    %setup10 -q -T -D -a 10
    %setup11 -q -T -D -a 11
    %setup12 -q -T -D -a 12
    %setup13 -q -T -D -a 13
%if "%{with_authcookie_alt}" == "yes"
    %patch0 -p0
%endif
    %patch1 -p0

%build

%install
    #   perform common prolog operations
    %{l_prefix}/bin/perl-openpkg prolog

    #   build and install individual modules
    %{l_prefix}/bin/perl-openpkg install -d %{SOURCE0}
    %{l_prefix}/bin/perl-openpkg install -d %{SOURCE1}
    %{l_prefix}/bin/perl-openpkg install -d %{SOURCE2}
    %{l_prefix}/bin/perl-openpkg install -d %{SOURCE3}
    %{l_prefix}/bin/perl-openpkg install -d %{SOURCE4}
    %{l_prefix}/bin/perl-openpkg install -d %{SOURCE5}
    %{l_prefix}/bin/perl-openpkg install -d %{SOURCE6}
    %{l_prefix}/bin/perl-openpkg install -d %{SOURCE7}
    %{l_prefix}/bin/perl-openpkg install -d %{SOURCE8}
    %{l_prefix}/bin/perl-openpkg install -d %{SOURCE9}
    %{l_prefix}/bin/perl-openpkg install -d %{SOURCE10}
    %{l_prefix}/bin/perl-openpkg install -d %{SOURCE11}
    %{l_prefix}/bin/perl-openpkg install -d %{SOURCE12}
    %{l_prefix}/bin/perl-openpkg install -d %{SOURCE13}

    #   perform common epilog operations
    %{l_prefix}/bin/perl-openpkg epilog

%files -f files

%clean
    rm -rf $RPM_BUILD_ROOT

