##
##  perl-www.spec -- OpenPKG RPM Specification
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
%define       V_libwww_perl          5.76
%define       V_uri                  1.29
%define       V_cgi                  3.01
%define       V_cgi_untaint          1.00
%define       V_cgi_auth             2.4.4
%define       V_cgi_simple           0.071
%define       V_cgi_echo             1.03
%define       V_cgi_lite             2.02
%define       V_cgi_panel            0.97
%define       V_cgi_application      3.1
%define       V_cgi_formbuilder      2.12
%define       V_cgi_formmagick       0.89
%define       V_cgi_minimal          1.11
%define       V_cgi_safe             1.24
%define       V_cgi_session          3.95
%define       V_fcgi                 0.67
%define       V_rpc_xml              0.53
%define       V_soap_lite            0.55
%define       V_soap_lite_smartproxy 0.11
%define       V_soap_payload         1.02
%define       V_www_mechanize        0.70

#   package information
Name:         perl-www
Summary:      Perl Module for WWW client and server behavior
URL:          http://www.cpan.org/
Vendor:       Perl Community
Packager:     The OpenPKG Project
Distribution: OpenPKG [BASE]
Group:        Language
License:      GPL/Artistic
Version:      20040111
Release:      20040111

#   list of sources
Source0:      http://www.cpan.org/modules/by-module/URI/URI-%{V_uri}.tar.gz
Source1:      http://www.cpan.org/modules/by-module/WWW/libwww-perl-%{V_libwww_perl}.tar.gz
Source2:      http://www.cpan.org/modules/by-module/CGI/CGI.pm-%{V_cgi}.tar.gz
Source3:      http://www.cpan.org/modules/by-module/CGI/CGI-Untaint-%{V_cgi_untaint}.tar.gz
Source4:      http://www.cpan.org/modules/by-module/CGI/CGI-Auth-%{V_cgi_auth}.tar.gz
Source5:      http://www.cpan.org/modules/by-module/CGI/Cgi-Simple-%{V_cgi_simple}.tar.gz
Source6:      http://www.cpan.org/modules/by-module/CGI/CGI-Echo-%{V_cgi_echo}.tgz
Source7:      http://www.cpan.org/modules/by-module/CGI/CGI-Lite-%{V_cgi_lite}.tar.gz
Source8:      http://www.cpan.org/modules/by-module/CGI/CGI-Panel-%{V_cgi_panel}.tar.gz
Source9:      http://www.cpan.org/modules/by-module/CGI/CGI-Application-%{V_cgi_application}.tar.gz
Source10:     http://www.cpan.org/modules/by-module/CGI/CGI-FormBuilder-%{V_cgi_formbuilder}.tar.gz
Source11:     http://www.cpan.org/modules/by-module/CGI/CGI-FormMagick-%{V_cgi_formmagick}.tar.gz
Source12:     http://www.cpan.org/modules/by-module/CGI/CGI-Minimal-%{V_cgi_minimal}.tar.gz
Source13:     http://www.cpan.org/modules/by-module/CGI/CGI-Safe-%{V_cgi_safe}.tar.gz
Source14:     http://www.cpan.org/modules/by-module/CGI/CGI-Session-%{V_cgi_session}.tar.gz
Source15:     http://www.cpan.org/modules/by-module/FCGI/FCGI-%{V_fcgi}.tar.gz
Source16:     http://www.cpan.org/modules/by-module/RPC/RPC-XML-%{V_rpc_xml}.tar.gz
Source17:     http://www.cpan.org/modules/by-module/SOAP/SOAP-Lite-%{V_soap_lite}.tar.gz
Source18:     http://www.cpan.org/modules/by-module/SOAP/SOAP-Lite-SmartProxy-%{V_soap_lite_smartproxy}.tar.gz
Source19:     http://www.cpan.org/modules/by-module/SOAP/SOAP-payload-%{V_soap_payload}.tar.gz
Source20:     http://www.cpan.org/modules/by-authors/id/P/PE/PETDANCE/WWW-Mechanize-%{V_www_mechanize}.tar.gz

#   build information
Prefix:       %{l_prefix}
BuildRoot:    %{l_buildroot}
BuildPreReq:  OpenPKG, openpkg >= 20021230, perl, perl-openpkg, perl-crypto, perl-mail, perl-xml, perl-net
PreReq:       OpenPKG, openpkg >= 20021230, perl, perl-openpkg, perl-crypto, perl-mail, perl-xml, perl-net
AutoReq:      no
AutoReqProv:  no

%description
    Various Perl modules related to World Wide Web (WWW):
    - libwww-perl (%{V_libwww_perl})
    - URI (%{V_uri})
    - CGI (%{V_cgi})
    - CGI::Application (%{V_cgi_application})
    - CGI::FormBuilder (%{V_cgi_formbuilder})
    - CGI::FormMagick (%{V_cgi_formmagick})
    - CGI::Minimal (%{V_cgi_minimal})
    - CGI::Safe (%{V_cgi_safe})
    - CGI::Session (%{V_cgi_session})
    - CGI::Untaint (%{V_cgi_untaint})
    - CGI::Auth (%{V_cgi_auth})
    - CGI::Simple (%{V_cgi_simple})
    - CGI::Echo (%{V_cgi_echo})
    - CGI::Lite (%{V_cgi_lite})
    - CGI::Panel (%{V_cgi_panel})
    - FCGI (%{V_fcgi})
    - RPC::XML (%{V_rpc_xml})
    - SOAP::Lite (%{V_soap_lite})
    - SOAP::Lite::SmartProxy (%{V_soap_lite_smartproxy})
    - SOAP::payload (%{V_soap_payload})
    - WWW::Mechanize (%{V_www_mechanize})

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
    %setup14 -q -T -D -a 14
    %setup15 -q -T -D -a 15
    %setup16 -q -T -D -a 16
    %setup17 -q -T -D -a 17
    %setup18 -q -T -D -a 18
    %setup19 -q -T -D -a 19
    %setup20 -q -T -D -a 20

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
    %{l_prefix}/bin/perl-openpkg install -d %{SOURCE14}
    %{l_prefix}/bin/perl-openpkg install -d %{SOURCE15}
    %{l_prefix}/bin/perl-openpkg install -d %{SOURCE16}
    %{l_prefix}/bin/perl-openpkg install -d %{SOURCE17}
    %{l_prefix}/bin/perl-openpkg install -d %{SOURCE18}
    %{l_prefix}/bin/perl-openpkg install -d %{SOURCE19}
    %{l_prefix}/bin/perl-openpkg install -d %{SOURCE20}

    #   cleanup installation
    ( cd $RPM_BUILD_ROOT%{l_prefix}/bin
      for prog in *.pl; do
          mv $prog `echo $prog | sed -e 's;\.pl$;;'`
      done
    ) || exit $?

    #   perform common epilog operations
    %{l_prefix}/bin/perl-openpkg epilog

%files -f files

%clean
    rm -rf $RPM_BUILD_ROOT

