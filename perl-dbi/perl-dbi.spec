##
##  perl-dbi.spec -- OpenPKG RPM Specification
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

#   versions of individual parts
%define       V_dbi            1.22
%define       V_dbd_oracle     1.12
%define       V_dbd_mysql      2.1017

#   optional support for installing mysql and oracle dependent modules
%ifndef       with_dbd_oracle
%define       with_dbd_oracle no
%endif
%ifndef       var_oracle_home
%define       var_oracle_home 0NUL0FIXME0
%endif
%ifndef       with_dbd_mysql
%define       with_dbd_mysql no
%endif

#   package information
Name:         perl-dbi
Summary:      Perl Modules for use with Berkeley-DB
URL:          http://www.cpan.org/
Vendor:       Perl Community
Packager:     The OpenPKG Project
Distribution: OpenPKG [EXP]
Group:        Language
License:      GPL/Artistic
Version:      20020524
Release:      20020524

#   list of sources
Source0:      http://www.cpan.org/modules/by-module/DBI/DBI-%{V_dbi}.tar.gz
Source1:      http://www.cpan.org/modules/by-module/DBD/DBD-Oracle-%{V_dbd_oracle}.tar.gz
Source2:      http://www.cpan.org/modules/by-module/DBD/DBD-mysql-%{V_dbd_mysql}.tar.gz

#   build information
Prefix:       %{l_prefix}
BuildRoot:    %{l_buildroot}
BuildPreReq:  OpenPKG, openpkg >= 20020206, perl
PreReq:       OpenPKG, openpkg >= 20020206, perl
AutoReq:      no
AutoReqProv:  no

%description
    Various modules for using the Berkeley-DB library from within Perl:
    - DBI::Shell (%{V_dbi})
    - DBI::ProxyServer (%{V_dbi})
    - DBD::ADO (%{V_dbi})
    - DBD::Proxy (%{V_dbi})
%if "%{with_dbd_oracle}" == "yes"
    - DBD::oracle (%{V_dbd_oracle})
%endif
%if "%{with_dbd_mysql}" == "yes"
    - DBD::mysql (%{V_dbd_mysql})
%endif

%prep
    %setup0  -q -c -n %{name}-%{version}
%if "%{with_dbd_oracle}" == "yes"
    %setup1  -q -T -D -a 1
%endif
%if "%{with_dbd_mysql}" == "yes"
    %setup2  -q -T -D -a 2
%endif

%build

%install
# FIXME FIXME This doesn't work at all, and I don't know why (don't ask) FIXME FIXME
# This should be a nested if test, but it seems that nesting is not allowed.
#%if (("%{with_dbd_oracle}" == "yes") -a ("%{var_oracle_home}" == "0NUL0FIXME0"))
#    echo "  You forgot to set the OpenPKG variable called var_oracle_home."
#    echo "  Type the same line you just used along with --define \"var_oracle_home <dir>\""
#    echo "  Without this, DBD::Oracle cannot install. Aborting..."
#    exit 1
#%endif

    rm -rf $RPM_BUILD_ROOT
    %{l_shtool} mkdir -f -p -m 755 $RPM_BUILD_ROOT%{l_prefix}/lib/perl5

    #   create a wrapper script which finds the includes
    eval `%{l_prefix}/bin/perl -V:version -V:archname`
    perl=$RPM_BUILD_ROOT/perl
    echo "#!/bin/sh" >$perl
    echo "exec %{l_prefix}/bin/perl \\" >>$perl
    echo " -I$RPM_BUILD_ROOT%{l_prefix}/lib/perl5/${version} \\" >>$perl
    echo " -I$RPM_BUILD_ROOT%{l_prefix}/lib/perl5/${version}/${archname} \\" >>$perl
    echo " -I$RPM_BUILD_ROOT%{l_prefix}/lib/perl5/site_perl \\" >>$perl
    echo " -I$RPM_BUILD_ROOT%{l_prefix}/lib/perl5/site_perl/${version} \\" >>$perl
    echo " -I$RPM_BUILD_ROOT%{l_prefix}/lib/perl5/site_perl/${version}/${archname} \\" >>$perl
    echo " \"\$@\"" >>$perl
    chmod a+x $perl

    #   determine general tools and arguments
    perlargs="PREFIX=$RPM_BUILD_ROOT%{l_prefix} PERL=$perl FULLPERL=$perl"
    make="%{l_make} %{l_mflags}"
    makeargs="PERL=$perl FULLPERL=$perl"

    #   make sure our Perl is used
    %{l_shtool} subst \
        -e "s:\$^X:'$perl':g" \
        `find . -name Makefile.PL -print`

    #   build DBI modules
    ( cd DBI-%{V_dbi}
      $perl Makefile.PL $perlargs
      $make $makeargs all
      $make $makeargs install
    )

%if "%{with_dbd_oracle}" == "yes"
    #   build DBD::oracle
    ORACLE_HOME=%{var_oracle_home}
    export ORACLE_HOME
    ( cd DBD-Oracle-%{V_dbd_oracle}
      $perl Makefile.PL $perlargs
      $make $makeargs all
      $make $makeargs install
    )
%endif

%if "%{with_dbd_mysql}" == "yes"
    #   build DBD::mysql
    ( cd DBD-mysql-%{V_dbd_mysql}
      $perl Makefile.PL $perlargs
      $make $makeargs all
      $make $makeargs install
    )
%endif

    # clean up
    find $RPM_BUILD_ROOT%{l_prefix} -name perllocal.pod -print | xargs rm -f
    find $RPM_BUILD_ROOT%{l_prefix} -name .packlist -print | xargs rm -f
    find $RPM_BUILD_ROOT%{l_prefix} -type d -depth -print | (xargs rmdir >/dev/null 2>&1 || true)

    # avoid conflicts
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

