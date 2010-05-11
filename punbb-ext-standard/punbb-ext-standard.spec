##
##  punbb-ext-standard.spec -- OpenPKG RPM Package Specification
##  Copyright (c) 2000-2010 OpenPKG Foundation e.V. <http://openpkg.net/>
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
%define       V_opkg     1.3s20100511
%define       V_snapshot 20100511

#   package information
Name:         punbb-ext-standard
Summary:      PunBB Extensions: Standard
URL:          http://punbb.informer.com/extensions/
Vendor:       Rickard Andersson et al.
Packager:     OpenPKG Foundation e.V.
Distribution: OpenPKG Community
Class:        EVAL
Group:        CMS
License:      GPL
Version:      %{V_opkg}
Release:      20100511

#   list of sources
Source0:      http://download.openpkg.org/components/versioned/punbb/punbb-extensions-%{V_snapshot}.tar.gz
Patch0:       punbb-ext-standard.patch

#   build information
BuildPreReq:  OpenPKG, openpkg >= 20100101
PreReq:       OpenPKG, openpkg >= 20100101
PreReq:       punbb

%description
    This is a package of standard PunBB extensions.

%track
    prog punbb-ext-standard = {
        version   = %{V_snapshot}
        url       = http://download.openpkg.org/components/versioned/punbb/
        regex     = punbb-extensions-(__VER__)\.tar\.gz
    }

%prep
    %setup -q -n punbb-extensions
    %patch -p0

%build

%install
    #   create installation hierarchy
    rm -rf $RPM_BUILD_ROOT
    %{l_shtool} mkdir -f -p -m 755 \
        $RPM_BUILD_ROOT%{l_prefix}/lib/punbb/extensions

    #   install extensions
    find . -name ".svn" -type d -print | xargs rm -rf
    find . -name "*.orig" -type f -print | xargs rm -f
    rm -rf pun_repository
    cp -rp pun* $RPM_BUILD_ROOT%{l_prefix}/lib/punbb/extensions/

    #   determine installation files
    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT \
        %{l_files_std} \
        '%not %dir %{l_prefix}/lib/punbb' \
        '%not %dir %{l_prefix}/lib/punbb/extensions' \
        '%attr(-,%{l_rusr},%{l_rgrp}) %{l_prefix}/lib/punbb/extensions/*' \
        '%attr(-,%{l_rusr},%{l_rgrp}) %{l_prefix}/lib/punbb/extensions/*/*' \
        '%attr(-,%{l_rusr},%{l_rgrp}) %{l_prefix}/lib/punbb/extensions/*/*/*'

%files -f files

%clean

