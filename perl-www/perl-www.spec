##
##  perl-www.spec -- OpenPKG RPM Specification
##  Copyright (c) 2000-2002 Cable & Wireless Deutschland GmbH
##  Copyright (c) 2000-2002 The OpenPKG Project <http://www.openpkg.org/>
##  Copyright (c) 2000-2002 Ralf S. Engelschall <rse@engelschall.com>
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
Name:         perl-www
Summary:      Perl Module for WWW client and server behavior
URL:          http://www.cpan.org/
Vendor:       Perl Community
Packager:     The OpenPKG Project
Distribution: OpenPKG [REL]
Group:        Language
License:      GPL/Artistic
Version:      20020306
Release:      20020306

#   list of sources
Source0:      ftp://ftp.cpan.org/pub/CPAN/modules/by-module/WWW/libwww-perl-5.64.tar.gz

#   build information
Prefix:       %{l_prefix}
BuildRoot:    %{l_buildroot}
BuildPreReq:  OpenPKG, openpkg >= 20020206, perl
PreReq:       OpenPKG, openpkg >= 20020206, perl
AutoReq:      no
AutoReqProv:  no

%description
    The libwww-perl collection is a set of Perl modules which provides
    a simple and consistent application programming interface to the
    World-Wide Web.

#   The following modules are included, but many will be taken out
#   URI::Attr           HTTP::Cookies      HTTP::Request::Common
#   URI::Escape         HTTP::Daemon       WWW::RobotRules
#   URI::URL            HTTP::Date         LWP::Conn
#   HTML::Entities      HTTP::Headers      LWP::MediaTypes
#   HTML::Formatter     HTTP::Message      LWP::Protocol
#   HTML::HeadParser    HTTP::Negotiate    LWP::RobotUA
#   HTML::LinkExtor     HTTP::Request      LWP::Simple
#   HTML::Parser        HTTP::Response     LWP::UA
#   HTML::TokeParser    HTTP::Status       LWP::UserAgent

%prep
    %setup -q -c -n %{name}-%{version}

%build

%install
    rm -rf $RPM_BUILD_ROOT
    %{l_shtool} mkdir -f -p -m 755 \
        $RPM_BUILD_ROOT%{l_prefix}/lib/perl5 \
        $RPM_BUILD_ROOT%{l_prefix}/man/man1 \
        $RPM_BUILD_ROOT%{l_prefix}/man/man3

    #   we only have one library and therefore one subdirectory
    cd `echo "%{SOURCE0}" | sed -e 's;^.*/\([^/]*\)\.tar\.gz$;\1;'`

    #   make sure our Perl is used
    perl=%{l_prefix}/bin/perl
    %{l_shtool} subst \
        -e "s:\$^X:'$perl':g" \
        `find . -name Makefile.PL -print`

    #   build LWP
    ( echo "INCLUDE = %{l_prefix}/include"
      echo "LIB = %{l_prefix}/lib"
    ) >config.in
    perlargs="PREFIX=$RPM_BUILD_ROOT%{l_prefix} PERL=$perl FULLPERL=$perl"
    $perl Makefile.PL $perlargs </dev/null
    %{l_make} %{l_mflags} PERL=$perl FULLPERL=$perl all
    %{l_make} %{l_mflags} PERL=$perl FULLPERL=$perl install
    cd ..

    #   strip down installation tree
    find $RPM_BUILD_ROOT%{l_prefix} -name perllocal.pod -print | xargs rm -f
    find $RPM_BUILD_ROOT%{l_prefix} -name .packlist -print | xargs rm -f
    find $RPM_BUILD_ROOT%{l_prefix} -type d -depth -print | (xargs rmdir >/dev/null 2>&1 || true)

    #   determine installed files
    eval `$perl -V:installarchlib -V:installprivlib -V:installsitearch -V:installsitelib`
    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT \
        %{l_files_std} \
        '%not %dir %{l_prefix}/lib/perl5' \
        '%not %dir %{l_prefix}/lib/perl5/*' \
        "%not %dir $installarchlib" \
        "%not %dir $installprivlib" \
        "%not %dir $installsitearch" \
        "%not %dir $installsitelib" \
        "%not %dir $installarchlib/auto" \
        "%not %dir $installprivlib/auto" \
        "%not %dir $installsitearch/auto" \
        "%not %dir $installsitelib/auto"

%files -f files

%clean
    rm -rf $RPM_BUILD_ROOT

