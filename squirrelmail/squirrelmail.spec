##
##  squirrelmail.spec -- OpenPKG RPM Specification
##  Copyright (c) 2000-2003 Cable & Wireless Deutschland GmbH
##  Copyright (c) 2000-2003 The OpenPKG Project <http://www.openpkg.org/>
##  Copyright (c) 2000-2003 Ralf S. Engelschall <rse@engelschall.com>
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

#   ms: JUNK status, because package is totally untested.

#   package information
Name:         squirrelmail
Summary:      SquirrelMail Webmail Client
URL:          http://www.squirrelmail.org/
Vendor:       Squirrelmail Organization
Packager:     The OpenPKG Project
Distribution: OpenPKG [JUNK]
Group:        Mail
License:      GPL
Version:      1.4.0
Release:      20030615

#   list of sources
Source0:      http://download.sourceforge.net/squirrelmail/squirrelmail-%{version}.tar.bz2

#   build information
Prefix:       %{l_prefix}
BuildRoot:    %{l_buildroot}
BuildPreReq:  OpenPKG, openpkg >= 20030103, perl, imapd, apache, apache::with_mod_php = yes
PreReq:       OpenPKG, openpkg >= 20030103, perl, imapd, apache, apache::with_mod_php = yes
AutoReq:      no
AutoReqProv:  no

%description
    SquirrelMail is a standards-based webmail package written in
    PHP4. It includes built-in pure PHP support for the IMAP and
    SMTP protocols, and all pages render in pure HTML 4.0 (with
    no Javascript) for maximum compatibility across browsers. It
    has very few requirements and is very easy to configure and
    install. SquirrelMail has all the functionality you would
    want from an email client, including strong MIME support,
    address books, and folder manipulation.

%prep
    %setup -q
    rm -f plugins/make_archive.pl
    #   rearrange the documentation
    mv AUTHORS ChangeLog COPYING INSTALL README UPGRADE doc/
    mv ReleaseNotes doc/ReleaseNotes.txt
    mv themes/README.themes doc/
    for fil in `find plugins -name "README*" -o -name INSTALL \
               -o -name CHANGES -o -name HISTORY`; do
        %{l_shtool} mkdir -f -p -m 755 doc/`dirname $fil`
        mv -f $fil $_
    done
    mv doc/plugins/squirrelspell/doc/README doc/plugins/squirrelspell
    rm -rf doc/plugins/squirrelspell/doc
    mv plugins/squirrelspell/doc/* doc/plugins/squirrelspell
    rm -f doc/plugins/squirrelspell/index.php
    rm -rf plugins/squirrelspell/doc
    #   fixup various files
    echo "left_refresh=300" >>data/default_pref
    %{l_shtool} subst \
        -e "s;__ATTDIR__;$RPM_BUILD_ROOT%{l_prefix}/var/squirrelmail/spool/attach/;g" \
        -e "s;__PREFSDIR__;$RPM_BUILD_ROOT%{l_prefix}/lib/squirrelmail/prefs/;g" \
        contrib/RPM/config.php.redhat

%build

%install
    rm -rf $RPM_BUILD_ROOT
    #   create directory structure
    %{l_shtool} mkdir -f -p -m 755 \
        $RPM_BUILD_ROOT%{l_prefix}/bin \
        $RPM_BUILD_ROOT%{l_prefix}/etc/fsl \
        $RPM_BUILD_ROOT%{l_prefix}/etc/rc.d \
        $RPM_BUILD_ROOT%{l_prefix}/etc/squirrelmail \
        $RPM_BUILD_ROOT%{l_prefix}/lib/squirrelmail/prefs \
        $RPM_BUILD_ROOT%{l_prefix}/share/squirrelmail/config \
        $RPM_BUILD_ROOT%{l_prefix}/var/squirrelmail/spool/attach
    #   install default_pref
    %{l_shtool} install -c -m 644 \
        data/default_pref \
        $RPM_BUILD_ROOT%{l_prefix}/lib/squirrelmail/prefs/
    #   install the config files
    %{l_shtool} install -c -m 644 \
        config/*.pl \
        config/*.php \
        contrib/RPM/config.php.redhat \
        $RPM_BUILD_ROOT%{l_prefix}/share/squirrelmail/config/
    #   rename default configuration
    mv -f \
        $RPM_BUILD_ROOT%{l_prefix}/share/squirrelmail/config/config.php.redhat \
        $RPM_BUILD_ROOT%{l_prefix}/share/squirrelmail/config/config.php
    #   install local config to both config and datadirs
    #   and install main index and contributed conf file
    %{l_shtool} install -c -m 644 \
        index.php \
        config/config_local.php \
        $RPM_BUILD_ROOT%{l_prefix}/share/squirrelmail/
    %{l_shtool} install -c -m 644 \
        config/config_local.php \
        contrib/RPM/squirrelmail.conf \
        $RPM_BUILD_ROOT%{l_prefix}/etc/squirrelmail/
    #   copy over the rest, a lot of stuff
    for dir in class functions help images include plugins src themes; do
        cp -rp $dir $RPM_BUILD_ROOT%{l_prefix}/share/squirrelmail/
    done
    #   determine package ingredients and tag config files
    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT \
        %{l_files_std} \
        '%config %{l_prefix}/etc/squirrelmail/*'

%files -f files

%clean
    rm -rf $RPM_BUILD_ROOT

