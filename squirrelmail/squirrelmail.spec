##
##  squirrelmail.spec -- OpenPKG RPM Specification
##  Copyright (c) 2000-2005 The OpenPKG Project <http://www.openpkg.org/>
##  Copyright (c) 2000-2005 Ralf S. Engelschall <rse@engelschall.com>
##  Copyright (c) 2000-2005 Cable & Wireless <http://www.cw.com/>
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
Name:         squirrelmail
Summary:      SquirrelMail Webmail Client
URL:          http://www.squirrelmail.org/
Vendor:       Squirrelmail Developers
Packager:     The OpenPKG Project
Distribution: OpenPKG
Class:        EVAL
Group:        Mail
License:      GPL
Version:      1.5.0
Release:      20040513

#   list of sources
Source0:      http://osdn.dl.sourceforge.net/squirrelmail/squirrelmail-%{version}.tar.bz2
Source1:      config.php

#   build information
Prefix:       %{l_prefix}
BuildRoot:    %{l_buildroot}
BuildPreReq:  OpenPKG, openpkg >= 20040130
PreReq:       OpenPKG, openpkg >= 20040130, imapd, MTA, apache, apache::with_mod_php = yes
AutoReq:      no
AutoReqProv:  no

%description
    SquirrelMail is a standards-based webmail package written in
    PHP4. It includes built-in pure PHP support for the IMAP and
    SMTP protocols, and all pages render in pure HTML 4.0 (with no
    Javascript) for maximum compatibility across browsers. It has
    very few requirements and is very easy to configure and install.
    SquirrelMail has all the functionality you would want from an email
    client, including strong MIME support, address books, and folder
    manipulation.

%track
    prog squirrelmail = {
        version   = %{version}
        url       = http://prdownloads.sourceforge.net/squirrelmail/
        regex     = squirrelmail-(__VER__)\.tar\.bz2
    }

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
    echo "left_refresh=300"                 >>data/default_pref
    echo "hour_format=1"                    >>data/default_pref
    echo "reply_citation_style=author_said" >>data/default_pref

%build

%install
    rm -rf $RPM_BUILD_ROOT

    #   create directory structure
    %{l_shtool} mkdir -f -p -m 755 \
        $RPM_BUILD_ROOT%{l_prefix}/bin \
        $RPM_BUILD_ROOT%{l_prefix}/etc/squirrelmail \
        $RPM_BUILD_ROOT%{l_prefix}/share/squirrelmail/prefs \
        $RPM_BUILD_ROOT%{l_prefix}/var/squirrelmail/spool/attach

    #   install default_pref
    %{l_shtool} install -c -m 644 \
        data/default_pref \
        $RPM_BUILD_ROOT%{l_prefix}/share/squirrelmail/prefs/

    #   install the config files
    l_fqdm=`%{l_shtool} echo -e %h%d`
    %{l_shtool} install -c -m 644 %{l_value -s -a} \
        -e "s;@l_fqdm@;${l_fqdm};g" \
        %{SOURCE config.php} \
        config/config_default.php \
        $RPM_BUILD_ROOT%{l_prefix}/etc/squirrelmail/
    %{l_shtool} install -c -m 644 \
        config/config_local.php \
        $RPM_BUILD_ROOT%{l_prefix}/share/squirrelmail/

    #   install the squirrelmail configuration perl script
    %{l_shtool} install -c -m 755 \
        -e 's;chdir($dir);chdir("%{l_prefix}/etc/squirrelmail");g' \
        -e 's;\.\./plugins;%{l_prefix}/share/squirrelmail/plugins;g' \
        -e 's;\.\./themes;%{l_prefix}/share/squirrelmail/themes;g' \
        -e 's;config/config_local.php;config_local.php;g' \
        config/conf.pl \
        $RPM_BUILD_ROOT%{l_prefix}/bin/squirrelconf

    #   install main index file to view in client browser
    %{l_shtool} install -c -m 644 \
        index.php \
        $RPM_BUILD_ROOT%{l_prefix}/share/squirrelmail/

    #   copy over the rest, a lot of stuff
    for dir in class functions help images include locale plugins src themes; do
        cp -rp $dir $RPM_BUILD_ROOT%{l_prefix}/share/squirrelmail/
    done

    #   replace false config paths throught
    %{l_shtool} subst \
        -e 's;SM_PATH \. \(.\)config/;\1%{l_prefix}/etc/squirrelmail/;g' \
        -e 's;require_once(SM_PATH \. \(.*\)%{l_prefix};require_once(\1%{l_prefix};g' \
        $RPM_BUILD_ROOT%{l_prefix}/share/squirrelmail/functions/*.php \
        $RPM_BUILD_ROOT%{l_prefix}/share/squirrelmail/include/*.php \
        $RPM_BUILD_ROOT%{l_prefix}/share/squirrelmail/plugins/abook_take/*.php \
        $RPM_BUILD_ROOT%{l_prefix}/share/squirrelmail/plugins/administrator/*.php \
        $RPM_BUILD_ROOT%{l_prefix}/share/squirrelmail/plugins/calendar/*.php \
        $RPM_BUILD_ROOT%{l_prefix}/share/squirrelmail/plugins/message_details/*.php \
        $RPM_BUILD_ROOT%{l_prefix}/share/squirrelmail/plugins/squirrelspell/*.php \
        $RPM_BUILD_ROOT%{l_prefix}/share/squirrelmail/src/*.php

    #   determine package ingredients and tag config files
    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT \
        %{l_files_std} \
        '%config %{l_prefix}/etc/squirrelmail/*' \
        '%config %{l_prefix}/share/squirrelmail/prefs/*' \
        '%attr(755,%{l_nusr},%{l_ngrp}) %{l_prefix}/share/squirrelmail/prefs' \
        '%attr(755,%{l_nusr},%{l_ngrp}) %{l_prefix}/var/squirrelmail/spool/attach'

%files -f files

%clean
    rm -rf $RPM_BUILD_ROOT

