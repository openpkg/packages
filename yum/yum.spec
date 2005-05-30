##
##  yum.spec -- OpenPKG RPM Package Specification
##  Copyright (c) 2000-2005 OpenPKG Foundation e.V. <http://openpkg.net/>
##  Copyright (c) 2000-2005 Ralf S. Engelschall <http://engelschall.com/>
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

#   FIXME MSvB: builds well but breaks at runtime due to
#   FIXME MSvB: missing python dependencies as indicated in
#   FIXME MSvB: %{l_prefix}/lib/python/site-packages/yum/__init__.py

#   package version
%define       V_yum_major  2.2
%define       V_yum_minor  1

#   package information
Name:         yum
Summary:      Automatic RPM Updater and Installer
URL:          http://linux.duke.edu/projects/yum/
Vendor:       Seth VIDAL
Packager:     OpenPKG
Distribution: OpenPKG
Class:        EVAL
Group:        Bootstrapping
License:      GPL
Version:      %{V_yum_major}.%{V_yum_minor}
Release:      20050530

#   list of sources
Source0:      http://linux.duke.edu/projects/yum/download/%{V_yum_major}/yum-%{version}.tar.gz

#   build information
Prefix:       %{l_prefix}
BuildRoot:    %{l_buildroot}
BuildPreReq:  OpenPKG, openpkg >= 20040130, python, make
PreReq:       OpenPKG, openpkg >= 20040130, python
AutoReq:      no
AutoReqProv:  no

%description
    Yum is a utility that can check for and automatically download and
    install updated RPM packages. Dependencies are obtained and downloaded
    automatically prompting the user as necessary.

%track
    prog yum = {
        version   = %{version}
        url       = http://linux.duke.edu/projects/yum/download/
        regex     = (2\.2)
        url       = http://linux.duke.edu/projects/yum/download/__NEWVER__/
        regex     = yum-(__VER__)\.tar\.gz
    }

%prep
    %setup -q
    %{l_shtool} subst \
        -e 's;\(mkdir -p \)\(\$(DESTDIR)/usr/share/man/man\){5,8};\1\2-5 \2-8;g' \
        -e 's;man-\([0-9]\);man\1;g' \
        docs/Makefile
    %{l_shtool} subst \
        -e 's;\(DESTDIR[})/\]]*\);\1%{l_prefix};g' \
        docs/Makefile \
        etc/Makefile \
        Makefile
    %{l_shtool} subst \
        -e 's;\(DESTDIR=`cd \$(DESTDIR)\)/cw\(\; pwd`\);\1\2;g' \
        Makefile
    %{l_shtool} subst \
        -e 's;^#!/usr/bin/python;#!%{l_prefix}/bin/python;' \
        `find . -name "*.py" -print` \
        bin/yum-arch
    %{l_shtool} subst \
        -e 's;/usr/share;%{l_prefix}/share;g' \
        -e 's;share/yum-cli;share/yum;g' \
        bin/* \
        *.pyc \
        *.py

%build
    %{l_make} %{l_mflags -O}

%install
    rm -rf $RPM_BUILD_ROOT
    %{l_make} %{l_mflags} install DESTDIR="$RPM_BUILD_ROOT"
    ( cd $RPM_BUILD_ROOT%{l_prefix}/usr && mv bin share .. ) || exit $?
    rmdir $RPM_BUILD_ROOT%{l_prefix}/usr
    ( cd $RPM_BUILD_ROOT%{l_prefix}/share && mv yum-cli yum ) || exit $?
    ( cd $RPM_BUILD_ROOT%{l_prefix}/lib && mv python* python ) || exit $?
    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT %{l_files_std}

%files -f files

%clean
    rm -rf $RPM_BUILD_ROOT

