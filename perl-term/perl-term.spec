##
##  perl-term.spec -- OpenPKG RPM Specification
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
%define       V_term_readkey       2.20
%define       V_term_inkey         1.02
%define       V_term_size          0.2
%define       V_term_query         2.0
%define       V_term_readline_gnu  1.12
%define       V_term_readline_perl 1.0203
%define       V_io_tty             1.02

#   package information
Name:         perl-term
Summary:      Perl Modules for use with Terminals
URL:          http://www.cpan.org/
Vendor:       Perl Community
Packager:     The OpenPKG Project
Distribution: OpenPKG [EXP]
Group:        Language
License:      GPL/Artistic
Version:      20020525
Release:      20020525

#   list of sources
Source0:      http://www.cpan.org/modules/by-module/Term/TermReadKey-%{V_term_readkey}.tar.gz
Source1:      http://www.cpan.org/modules/by-module/Term/Term-InKey-%{V_term_inkey}.tar.gz
Source2:      http://www.cpan.org/modules/by-module/Term/Term-Size-%{V_term_size}.tar.gz
Source3:      http://www.cpan.org/modules/by-module/Term/Term-Query-%{V_term_query}.tar.gz
Source4:      http://www.cpan.org/modules/by-module/Term/Term-ReadLine-Gnu-%{V_term_readline_gnu}.tar.gz
Source5:      http://www.cpan.org/modules/by-module/Term/Term-ReadLine-Perl-%{V_term_readline_perl}.tar.gz
Source6:      http://www.cpan.org/modules/by-module/IO/IO-Tty-%{V_io_tty}.tar.gz

#   build information
Prefix:       %{l_prefix}
BuildRoot:    %{l_buildroot}
BuildPreReq:  OpenPKG, openpkg >= 20020206, perl, readline
PreReq:       OpenPKG, openpkg >= 20020206, perl
AutoReq:      no
AutoReqProv:  no

%description
    Various Perl modules for use on Terminals:
    - Term::ReadKey (%{V_term_readkey})
    - Term::InKey (%{V_term_inkey})
    - Term::Size (%{V_term_size})
    - Term::Query (%{V_term_query})
    - Term::ReadLine::Gnu (%{V_term_readline_gnu})
    - Term::ReadLine::Perl (%{V_term_readline_perl})
    - IO::Tty (%{V_io_tty})
    - IO::Pty (%{V_io_tty})

%prep
    %setup0  -q -c -n %{name}-%{version}
    %setup1  -q -T -D -a 1
    %setup2  -q -T -D -a 2
    %setup3  -q -T -D -a 3
    %setup4  -q -T -D -a 4
    %setup5  -q -T -D -a 5
    %setup6  -q -T -D -a 6

%build

%install
    rm -rf $RPM_BUILD_ROOT
    %{l_shtool} mkdir -f -p -m 755 \
        $RPM_BUILD_ROOT%{l_prefix}/lib/perl5 \
        $RPM_BUILD_ROOT%{l_prefix}/man/man3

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
    chmod -R u+w .
    %{l_shtool} subst \
        -e "s:\$^X:'$perl':g" \
        `find . -name Makefile.PL -print`

    #   build Term::ReadKey
    ( cd TermReadKey-%{V_term_readkey}
      $perl Makefile.PL $perlargs
      $make $makeargs all
      $make $makeargs install
    )

    #   build Term::InKey
    ( cd Term-InKey-%{V_term_inkey}
      $perl Makefile.PL $perlargs
      $make $makeargs all
      $make $makeargs install
    )

    #   build Term::Size
    ( cd Term-Size-%{V_term_size}
      $perl Makefile.PL $perlargs
      $make $makeargs all
      $make $makeargs install
    )
    
    #   build Term::Query
    ( cd Term-Query-%{V_term_query}
      $perl Makefile.PL $perlargs
      $make $makeargs all
      $make $makeargs install
    )

    #   build Term::ReadLine::Gnu
    ( cd Term-ReadLine-Gnu-%{V_term_readline_gnu}
      $perl Makefile.PL $perlargs --includedir=%{l_prefix}/include/readline --libdir=%{l_prefix}/lib
      $make $makeargs all
      $make $makeargs install
    )

    #   build Term::ReadLine::Perl
    ( cd Term-ReadLine-Perl-%{V_term_readline_perl}
      $perl Makefile.PL $perlargs
      $make $makeargs all
      $make $makeargs install
    )

    #   build IO::Tty and IO::Pty
    ( cd IO-Tty-%{V_io_tty}
      $perl Makefile.PL $perlargs
      $make $makeargs all
      $make $makeargs install
    )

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

