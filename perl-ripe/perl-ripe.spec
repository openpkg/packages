##
##  perl-ripe.spec -- OpenPKG RPM Specification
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

#   perl versions
%define       V_perl  5.8.4

#   package information
Name:         perl-ripe
Summary:      Perl Modules for use with RIPE servers
URL:          http://www.ripe.net/
Vendor:       Timur Bakeyev
Packager:     The OpenPKG Project
Distribution: OpenPKG
Class:        EVAL
Group:        Language
License:      RIPE NCC
Version:      1.03
Release:      20040422

#   list of sources
Source0:      perl-ripe.tar.gz

#   build information
Prefix:       %{l_prefix}
BuildRoot:    %{l_buildroot}
BuildPreReq:  OpenPKG, openpkg >= 20040130, perl >= %{V_perl}, perl-openpkg >= %{V_perl}-20040126
PreReq:       OpenPKG, openpkg >= 20040130, perl >= %{V_perl}, perl-net
AutoReq:      no
AutoReqProv:  no

%description
    Perl modules for use with RIPE and WHOIS servers:
    - RipeWhois::FormatMode (1.03)
    - RipeWhois::
    - Whois:: (1.04)

%track
    prog perl-ripe = {
        disabled
        comment   = "ms: RipeWhois and Whois modules are not publicly available"
        version   = %{version}
        url       = ftp://this.is.broken/
        regex     = perl-ripe-(__VER__)\.tar\.gz
    }

%prep
    %setup -q -n perl-ripe

%build

%install
    rm -rf $RPM_BUILD_ROOT
    %{l_shtool} mkdir -f -p -m 755 \
        $RPM_BUILD_ROOT%{l_prefix}/lib/perl/site_perl/%{V_perl}/RipeWhois
    %{l_shtool} install -c -m 444 \
        FormatMode.pm \
        $RPM_BUILD_ROOT%{l_prefix}/lib/perl/site_perl/%{V_perl}/RipeWhois/
    %{l_shtool} install -c -m 444 \
        RipeWhois.pm \
        Whois.pm \
        $RPM_BUILD_ROOT%{l_prefix}/lib/perl/site_perl/%{V_perl}/
    %{l_prefix}/bin/perl-openpkg -F perl-openpkg-files fixate cleanup
    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT %{l_files_std} `cat perl-openpkg-files`

%files -f files

%clean
    rm -rf $RPM_BUILD_ROOT

