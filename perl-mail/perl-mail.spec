##
##  perl-mail.spec -- OpenPKG RPM Specification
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
%define       V_base64            2.12
%define       V_sendmail          0.78
%define       V_mailtools         1.50
%define       V_mimetools         5.411
%define       V_mimelite          2.117

#   package information
Name:         perl-mail
Summary:      Perl Modules for use with email
URL:          http://www.cpan.org/
Vendor:       Perl Community
Packager:     The OpenPKG Project
Distribution: OpenPKG [BASE]
Group:        Language
License:      GPL/Artistic
Version:      20020904
Release:      20020904

#   list of sources
Source0:      http://www.cpan.org/modules/by-module/MIME/MIME-Base64-%{V_base64}.tar.gz
Source1:      http://www.cpan.org/modules/by-module/Mail/Mail-Sendmail-%{V_sendmail}.tar.gz
Source2:      http://www.cpan.org/modules/by-module/Mail/MailTools-%{V_mailtools}.tar.gz
Source3:      http://www.cpan.org/modules/by-module/MIME/MIME-tools-%{V_mimetools}.tar.gz
Source4:      http://www.cpan.org/modules/by-module/MIME/MIME-Lite-%{V_mimelite}.tar.gz

#   build information
Prefix:       %{l_prefix}
BuildRoot:    %{l_buildroot}
BuildPreReq:  OpenPKG, openpkg >= 20020206, perl, perl-ds
PreReq:       OpenPKG, openpkg >= 20020206, perl, perl-ds
AutoReq:      no
AutoReqProv:  no

%description
    Perl modules for use with email:
    - MIME::Base64 (%{V_base64})
    - Mail::Sendmail (%{V_sendmail})
    - Mail::Address (%{V_mailtools})
    - Mail::Cap (%{V_mailtools})
    - Mail::Field (%{V_mailtools})
    - Mail::Filter (%{V_mailtools})
    - Mail::Header (%{V_mailtools})
    - Mail::Internet (%{V_mailtools})
    - Mail::Mailer (%{V_mailtools})
    - Mail::Send (%{V_mailtools})
    - Mail::Util (%{V_mailtools})
    - Mail::Field::AddrList (%{V_mailtools})
    - Mail::Field::Date (%{V_mailtools})
    - Mail::Mailer::mail (%{V_mailtools})
    - Mail::Mailer::qmail (%{V_mailtools})
    - Mail::Mailer::rfc822 (%{V_mailtools})
    - Mail::Mailer::sendmail (%{V_mailtools})
    - Mail::Mailer::smtp (%{V_mailtools})
    - Mail::Mailer::test (%{V_mailtools})
    - MIME::Body (%{V_mimetools})
    - MIME::Entity (%{V_mimetools})
    - MIME::Head (%{V_mimetools})
    - MIME::Parser (%{V_mimetools})
    - MIME::Tools (%{V_mimetools})
    - MIME::WordDecoder (%{V_mimetools})
    - MIME::Words (%{V_mimetools})
    - MIME::Decoder::Base64 (%{V_mimetools})
    - MIME::Decoder::Binary (%{V_mimetools})
    - MIME::Decoder::Gzip64 (%{V_mimetools})
    - MIME::Decoder::NBit (%{V_mimetools})
    - MIME::Decoder::QuotedPrint (%{V_mimetools})
    - MIME::Decoder::UU (%{V_mimetools})
    - MIME::Field::ConTraEnc (%{V_mimetools})
    - MIME::Field::ContDisp (%{V_mimetools})
    - MIME::Field::ContType (%{V_mimetools})
    - MIME::Field::ParamVal (%{V_mimetools})
    - MIME::Parser::Filer (%{V_mimetools})
    - MIME::Parser::Reader (%{V_mimetools})
    - MIME::Parser::Results (%{V_mimetools})
    - MIME::Lite (%{V_mimelite})

%prep
    %setup0 -q -c -n %{name}-%{version}
    %setup1  -q -T -D -a 1
    %setup2  -q -T -D -a 2
    %setup3  -q -T -D -a 3
    %setup4  -q -T -D -a 4

%build

%install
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

    # uncompress and build modules
    for mod in %{SOURCE0} %{SOURCE1} %{SOURCE2} %{SOURCE3} %{SOURCE4}; do
        dir=`echo "$mod" | sed -e 's;^.*/\([^/]*\)\.tar\.gz$;\1;'`
        cd $dir
        chmod -R u+rw .
        cp Makefile.PL Makefile.PL.orig
        sed -e "s:\$^X:'$perl':g" <Makefile.PL.orig >Makefile.PL
        $perl Makefile.PL PREFIX=$RPM_BUILD_ROOT%{l_prefix} PERL=$perl FULLPERL=$perl </dev/null
        %{l_make} %{l_mflags} PERL=$perl FULLPERL=$perl all
        %{l_make} %{l_mflags} PERL=$perl FULLPERL=$perl install
        cd ..
    done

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

