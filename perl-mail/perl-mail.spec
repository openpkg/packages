##
##  perl-mail.spec -- OpenPKG RPM Specification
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
%define       V_mail_box                2.054
%define       V_mail_imapclient         2.2.9
%define       V_mail_mbox_messageparser 1.14
%define       V_mail_mboxparser         0.45
%define       V_mail_sender             0.8.10
%define       V_mail_sendmail           0.79
%define       V_mailtools               1.60
%define       V_mime_base64             3.00
%define       V_mime_explode            0.29
%define       V_mime_lite               3.01
%define       V_mime_tools              5.411
%define       V_mime_types              1.12
%define       V_user_identity           0.07
%define       V_mail_spamassassin       2.63

#   package information
Name:         perl-mail
Summary:      Perl Modules for use with email
URL:          http://www.cpan.org/
Vendor:       Perl Community
Packager:     The OpenPKG Project
Distribution: OpenPKG
Class:        BASE
Group:        Language
License:      GPL/Artistic
Version:      20040210
Release:      20040210

#   list of sources
Source0:      http://www.cpan.org/modules/by-module/Mail/MailTools-%{V_mailtools}.tar.gz
Source1:      http://www.cpan.org/modules/by-module/MIME/MIME-tools-%{V_mime_tools}.tar.gz
Source2:      http://www.cpan.org/modules/by-module/MIME/MIME-Lite-%{V_mime_lite}.tar.gz
Source3:      http://www.cpan.org/modules/by-module/MIME/MIME-Base64-%{V_mime_base64}.tar.gz
Source4:      http://www.cpan.org/modules/by-module/MIME/MIME-Explode-%{V_mime_explode}.tar.gz
Source5:      http://www.cpan.org/modules/by-module/MIME/MIME-Types-%{V_mime_types}.tar.gz
Source6:      http://www.cpan.org/modules/by-module/User/User-Identity-%{V_user_identity}.tar.gz
Source7:      http://www.cpan.org/modules/by-module/Mail/Mail-IMAPClient-%{V_mail_imapclient}.tar.gz
Source8:      http://www.cpan.org/modules/by-module/Mail/Mail-Box-%{V_mail_box}.tar.gz
Source9:      http://www.cpan.org/modules/by-module/Mail/Mail-MboxParser-%{V_mail_mboxparser}.tar.gz
Source10:     http://www.cpan.org/modules/by-module/Mail/Mail-Mbox-MessageParser-%{V_mail_mbox_messageparser}.tar.gz
Source11:     http://www.cpan.org/modules/by-module/Mail/Mail-Sendmail-%{V_mail_sendmail}.tar.gz
Source12:     http://www.cpan.org/modules/by-module/Mail/Mail-Sender-%{V_mail_sender}.tar.gz
Source13:     http://www.cpan.org/modules/by-module/Mail/Mail-SpamAssassin-%{V_mail_spamassassin}.tar.gz

#   build information
Prefix:       %{l_prefix}
BuildRoot:    %{l_buildroot}
BuildPreReq:  OpenPKG, openpkg >= 20040130, perl, perl-openpkg >= 20040126, perl-ds, perl-util >= 20031204
PreReq:       OpenPKG, openpkg >= 20040130, perl, perl-openpkg >= 20040126, perl-ds, perl-util >= 20031204
AutoReq:      no
AutoReqProv:  no

%description
    Perl modules for use with email:
    - MIME::Base64 (%{V_mime_base64})
    - MIME::Explode (%{V_mime_explode})
    - MIME::Lite (%{V_mime_lite})
    - MIME::Types (%{V_mime_types})
    - MIME::XXX (%{V_mime_tools})
    - Mail::Box (%{V_mail_box})
    - Mail::IMAPClient (%{V_mail_imapclient})
    - Mail::Mbox::MessageParser (%{V_mail_mbox_messageparser})
    - Mail::Sender (%{V_mail_sender})
    - Mail::Sendmail (%{V_mail_sendmail})
    - Mail::XXX (%{V_mailtools})
    - Mail::SpamAssassin (%{V_mail_spamassassin})
    - User::Identity (%{V_user_identity})

%track
    prog perl-mail:Mail-Box = {
        version   = %{V_mail_box}
        url       = http://www.cpan.org/modules/by-module/Mail/
        regex     = Mail-Box-(__VER__)\.tar\.gz
    }
    prog perl-mail:Mail-IMAPClient = {
        version   = %{V_mail_imapclient}
        url       = http://www.cpan.org/modules/by-module/Mail/
        regex     = Mail-IMAPClient-(__VER__)\.tar\.gz
    }
    prog perl-mail:Mail-Mbox-MessageParser = {
        version   = %{V_mail_mbox_messageparser}
        url       = http://www.cpan.org/modules/by-module/Mail/
        regex     = Mail-Mbox-MessageParser-(__VER__)\.tar\.gz
    }
    prog perl-mail:Mail-MboxParser = {
        version   = %{V_mail_mboxparser}
        url       = http://www.cpan.org/modules/by-module/Mail/
        regex     = Mail-MboxParser-(__VER__)\.tar\.gz
    }
    prog perl-mail:Mail-Sender = {
        version   = %{V_mail_sender}
        url       = http://www.cpan.org/modules/by-module/Mail/
        regex     = Mail-Sender-(__VER__)\.tar\.gz
    }
    prog perl-mail:Mail-Sendmail = {
        version   = %{V_mail_sendmail}
        url       = http://www.cpan.org/modules/by-module/Mail/
        regex     = Mail-Sendmail-(__VER__)\.tar\.gz
    }
    prog perl-mail:MailTools = {
        version   = %{V_mailtools}
        url       = http://www.cpan.org/modules/by-module/Mail/
        regex     = MailTools-(\d+\.\d\d)\.tar\.gz
    }
    prog perl-mail:SpamAssassin = {
        version   = %{V_mail_spamassassin}
        url       = http://www.cpan.org/modules/by-module/Mail/
        regex     = Mail-SpamAssassin-(__VER__)\.tar\.gz
    }
    prog perl-mail:MIME-Base64 = {
        version   = %{V_mime_base64}
        url       = http://www.cpan.org/modules/by-module/MIME/
        regex     = MIME-Base64-(__VER__)\.tar\.gz
    }
    prog perl-mail:MIME-Explode = {
        version   = %{V_mime_explode}
        url       = http://www.cpan.org/modules/by-module/MIME/
        regex     = MIME-Explode-(__VER__)\.tar\.gz
    }
    prog perl-mail:MIME-Lite = {
        version   = %{V_mime_lite}
        url       = http://www.cpan.org/modules/by-module/MIME/
        regex     = MIME-Lite-(__VER__)\.tar\.gz
    }
    prog perl-mail:MIME-tools = {
        version   = %{V_mime_tools}
        url       = http://www.cpan.org/modules/by-module/MIME/
        regex     = MIME-tools-(\d+\.\d+)\.tar\.gz
    }
    prog perl-mail:MIME-Types = {
        version   = %{V_mime_types}
        url       = http://www.cpan.org/modules/by-module/MIME/
        regex     = MIME-Types-(__VER__)\.tar\.gz
    }
    prog perl-mail:User-Identity = {
        version   = %{V_user_identity}
        url       = http://www.cpan.org/modules/by-module/User/
        regex     = User-Identity-(__VER__)\.tar\.gz
    }

%prep
    %setup -q -c
    %setup -q -T -D -a 1
    %setup -q -T -D -a 2
    %setup -q -T -D -a 3
    %setup -q -T -D -a 4
    %setup -q -T -D -a 5
    %setup -q -T -D -a 6
    %setup -q -T -D -a 7
    %setup -q -T -D -a 8
    %setup -q -T -D -a 9
    %setup -q -T -D -a 10
    %setup -q -T -D -a 11
    %setup -q -T -D -a 12
    %setup -q -T -D -a 13
    %{l_shtool} subst \
        -e 's/\(has_readkey\) =[^;]*/\1 = 0/' \
        Mail-Box-*/Makefile.PL

%build

%install
    %{l_prefix}/bin/perl-openpkg prepare
    %{l_prefix}/bin/perl-openpkg -d %{SOURCE0}  configure build install
    %{l_prefix}/bin/perl-openpkg -d %{SOURCE1}  configure build install
    %{l_prefix}/bin/perl-openpkg -d %{SOURCE2}  configure build install
    %{l_prefix}/bin/perl-openpkg -d %{SOURCE3}  configure build install
    %{l_prefix}/bin/perl-openpkg -d %{SOURCE4}  configure build install
    %{l_prefix}/bin/perl-openpkg -d %{SOURCE5}  configure build install
    %{l_prefix}/bin/perl-openpkg -d %{SOURCE6}  configure build install
    %{l_prefix}/bin/perl-openpkg -d %{SOURCE7}  configure build install
    %{l_prefix}/bin/perl-openpkg -d %{SOURCE8}  configure build install
    %{l_prefix}/bin/perl-openpkg -d %{SOURCE9}  configure build install
    %{l_prefix}/bin/perl-openpkg -d %{SOURCE10} configure build install
    %{l_prefix}/bin/perl-openpkg -d %{SOURCE11} configure build install
    %{l_prefix}/bin/perl-openpkg -d %{SOURCE12} configure build install
    %{l_prefix}/bin/perl-openpkg -d %{SOURCE13} configure build install
    %{l_prefix}/bin/perl-openpkg -F perl-openpkg-files fixate cleanup
    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT %{l_files_std} `cat perl-openpkg-files`

%files -f files

%clean
    rm -rf $RPM_BUILD_ROOT

