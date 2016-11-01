##
##  upd.spec -- OpenPKG RPM Package Specification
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
%define       V_upd      1.1.14
%define       V_upd_snap 20161101

#   package information
Name:         upd
Summary:      Upgrade Package Dependencies
URL:          https://github.com/rse/upd
Vendor:       Ralf S. Engelschall
Packager:     OpenPKG Foundation e.V.
Distribution: OpenPKG Community
Class:        EVAL
Group:        Development
License:      MIT
Version:      %{V_upd}
Release:      20161101

#   list of sources
Source0:      http://download.openpkg.org/components/versioned/upd/upd-%{V_upd}-%{V_upd_snap}.tar.gz
Source1:      upd.sh

#   build information
BuildPreReq:  OpenPKG, openpkg >= 20160101
PreReq:       OpenPKG, openpkg >= 20160101, node

%description
    This is a small Command-Line Interface (CLI) around the excellent
    npm-check-updates Node module for upgrading the package dependencies
    in an NPM package.json or Bower bower.json configuration file while
    strictly preserving the formatting of the existing JSON syntax.

%track
    prog upd = {
        version   = %{V_upd}-%{V_upd_snap}
        url       = http://download.openpkg.org/components/versioned/upd/
        regex     = upd-(__VER__)\.tar\.gz
    }

%prep
    %setup -q -c

%build
    find . -name ".npmignore" -print | xargs rm -f
    find . -name ".travis.yml" -print | xargs rm -f
    find . -name "Makefile" -print | xargs rm -f
    find . -name "History*" -print | xargs rm -f
    find . -name "Readme*" -print | xargs rm -f
    find . -name "ReadMe*" -print | xargs rm -f
    find . -name "README*" -print | xargs rm -f
    find . -name "*LICENSE*" -print | xargs rm -f
    find . -name "CHANGELOG*" -print | xargs rm -f
    find . -name "GNU*" -print | xargs rm -f
    find . -name "CNAME*" -print | xargs rm -f
    find . -name "test" -type d -print | xargs rm -rf

%install
    %{l_shtool} mkdir -f -p -m 755 \
        $RPM_BUILD_ROOT%{l_prefix}/bin \
        $RPM_BUILD_ROOT%{l_prefix}/lib/upd
    %{l_shtool} install -c -m 755 %{l_value -s -a} \
        %{SOURCE upd.sh} \
        $RPM_BUILD_ROOT%{l_prefix}/bin/upd
    cp -rp \
        node_modules/* \
        $RPM_BUILD_ROOT%{l_prefix}/lib/upd/
    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT %{l_files_std}

%files -f files

%clean

