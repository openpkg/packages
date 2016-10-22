##
##  gitlist.spec -- OpenPKG RPM Package Specification
##  Copyright (c) 2000-2016 OpenPKG Foundation e.V. <http://openpkg.net/>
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

#   package version
%define       V_gitlist      0.5.0
%define       V_gitlist_snap 20161022

#   package information
Name:         gitlist
Summary:      Git Repository Browser
URL:          http://gitlist.org/
Vendor:       Klaus Silveira
Packager:     OpenPKG Foundation e.V.
Distribution: OpenPKG Community
Class:        EVAL
Group:        SCM
License:      MIT
Version:      %{V_gitlist}
Release:      20161022

#   list of sources
Source0:      http://download.openpkg.org/components/versioned/gitlist/gitlist-%{V_gitlist_snap}.tar.gz
Source1:      gitlist-apache.conf
Source2:      gitlist-config.ini
Patch0:       gitlist.patch

#   build information
BuildPreReq:  OpenPKG, openpkg >= 20160101
PreReq:       OpenPKG, openpkg >= 20160101
PreReq:       git
PreReq:       git-apache
PreReq:       apache
PreReq:       apache-php

%description
    GitList is an elegant and modern web interface for interacting with
    multiple git repositories. It allows you to browse repositories
    using your favorite browser, viewing files under different
    revisions, commit history, diffs. It also generates RSS feeds for
    each repository, allowing you to stay up-to-date with the latest
    changes anytime, anywhere.

%track
    prog gitlist:release = {
        version   = %{V_gitlist}
        url       = https://github.com/klaussilveira/gitlist/releases
        regex     = (\d+\.\d+\.\d+)\.tar\.gz
    }
    prog gitlist:snapshot = {
        version   = %{V_gitlist_snap}
        url       = http://download.openpkg.org/components/versioned/gitlist/
        regex     = gitlist-(__VER__)\.tar\.gz
    }

%prep
    %setup -q -n gitlist
    %patch -p0

%build
    #   get rid of problematic and not necessary files
    rm -rf vendor/symfony/finder/Symfony/Component/Finder/Tests
    rm -rf vendor/twig/twig/test

    #   remove useless files
    rm -f README.md INSTALL.md LICENSE.txt
    rm -f config.ini-example

    #   create runtime directory
    mkdir cache

    #   change path to configuration file
    %{l_shtool} subst \
        -e 's;config\.ini;%{l_prefix}/etc/gitlist/gitlist.ini;g' \
        index.php

%install
    #   create installation hierarchy
    %{l_shtool} mkdir -f -p -m 755 \
        $RPM_BUILD_ROOT%{l_prefix}/etc/gitlist \
        $RPM_BUILD_ROOT%{l_prefix}/etc/apache/apache.d \
        $RPM_BUILD_ROOT%{l_prefix}/libexec/gitlist

    #   install configuration files
    %{l_shtool} install -c -m 644 %{l_value -s -a} \
        %{SOURCE gitlist-config.ini} $RPM_BUILD_ROOT%{l_prefix}/etc/gitlist/gitlist.ini
    %{l_shtool} install -c -m 644 %{l_value -s -a} \
        %{SOURCE gitlist-apache.conf} $RPM_BUILD_ROOT%{l_prefix}/etc/apache/apache.d/gitlist.conf

    #   install program files
    cp -rp * \
        $RPM_BUILD_ROOT%{l_prefix}/libexec/gitlist/

    #   determine installation files
    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT \
        %{l_files_std} \
        '%config %{l_prefix}/etc/gitlist/*'

%files -f files

%clean

