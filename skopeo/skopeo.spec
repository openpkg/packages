##
##  skopeo.spec -- OpenPKG RPM Package Specification
##  Copyright (c) 2000-2022 OpenPKG Project <http://openpkg.org/>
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
%define       V_skopeo_base 1.9.1
%define       V_skopeo_snap 20220726

#   package information
Name:         skopeo
Summary:      Docker Registry Remote Access
URL:          https://github.com/containers/skopeo
Vendor:       Red Hat
Packager:     OpenPKG Project
Distribution: OpenPKG Community
Class:        EVAL
Group:        Web
License:      Apache
Version:      %{V_skopeo_base}.%{V_skopeo_snap}
Release:      20220726

#   list of sources
Source0:      http://download.openpkg.org/components/versioned/skopeo/skopeo-%{V_skopeo_snap}.tar.xz
Patch0:       skopeo.patch

#   build information
BuildPreReq:  OpenPKG, openpkg >= 20160101, go, md2man
PreReq:       OpenPKG, openpkg >= 20160101

%description
    Skopeo is a command line utility that performs various operations
    on container images and image repositories. Skopeo can work with
    OCI images as well as the original Docker v2 images. Skopeo works
    with API V2 registries such as Docker registries, the Atomic
    registry, private registries, local directories and local OCI-layout
    directories.

%track
    prog skopeo:release = {
        version   = %{V_skopeo_base}
        url       = https://github.com/containers/skopeo/releases
        regex     = v(\d+\.\d+\.\d+)\.tar\.gz
    }
    prog skopeo:snapshot = {
        version   = %{V_skopeo_snap}
        url       = http://download.openpkg.org/components/versioned/skopeo/
        regex     = skopeo-(__VER__)\.tar\.xz
    }

%prep
    %setup -q -n skopeo
    %patch -p0

%build
    #   build program
    export GOPATH=`pwd`
    cd src/github.com/containers/skopeo
    %{l_shtool} subst -e 's;/bin/bash;%{l_bash};g' */*.sh
    %{l_shtool} subst -e 's;/etc/containers/policy.json;%{l_prefix}/etc/skopeo/policy.json;' \
        vendor/github.com/containers/image/v5/signature/policy_config.go
    %{l_make} %{l_mflags} SHELL=%{l_bash} bin/skopeo

    #   build manpages
    %{l_make} %{l_mflags} SHELL=%{l_bash} docs

%install
    #   create directory hierarchy
    %{l_shtool} mkdir -f -p -m 755 \
        $RPM_BUILD_ROOT%{l_prefix}/bin \
        $RPM_BUILD_ROOT%{l_prefix}/etc/skopeo \
        $RPM_BUILD_ROOT%{l_prefix}/man/man1

    #   install program
    %{l_shtool} install -c -s -m 755 \
        src/github.com/containers/skopeo/bin/skopeo \
        $RPM_BUILD_ROOT%{l_prefix}/bin/

    #   install manpages
    %{l_shtool} install -c -m 644 \
        src/github.com/containers/skopeo/docs/*.1 \
        $RPM_BUILD_ROOT%{l_prefix}/man/man1/

    #   install policy file
    %{l_shtool} install -c -m 644 \
        src/github.com/containers/skopeo/default-policy.json \
        $RPM_BUILD_ROOT%{l_prefix}/etc/skopeo/policy.json

    #   determine installation files
    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT \
        %{l_files_std} \
        '%config %{l_prefix}/etc/skopeo/*'

%files -f files

%clean

