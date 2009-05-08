##
##  ns4.spec -- OpenPKG RPM Package Specification
##  Copyright (c) 2000-2009 OpenPKG Foundation e.V. <http://openpkg.net/>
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
%define       V_opkg 4.30
%define       V_dist 430

#   package information
Name:         ns4
Summary:      Remote Device Configuration Tool
URL:          http://www.noodles.org.uk/
Vendor:       Chris Mason
Packager:     OpenPKG Foundation e.V.
Distribution: OpenPKG Community
Class:        EVAL
Group:        Language
License:      BSD
Version:      %{V_opkg}
Release:      20090508

#   list of sources
Source0:      http://www.noodles.org.uk/files/ns%{V_dist}.tar.gz

#   build information
Prefix:       %{l_prefix}
BuildRoot:    %{l_buildroot}
BuildPreReq:  OpenPKG, openpkg >= 20060823
PreReq:       OpenPKG, openpkg >= 20060823, perl, perl-sys, yaml, yaml::with_perl = yes
AutoReq:      no
AutoReqProv:  no

%description
    ns4 is a configuration management tool for remote devices.

%track
    prog ns4 = {
        version   = %{V_dist}
        url       = http://www.noodles.org.uk/
        regex     = ns4(__VER__)\.tar\.gz
    }

%prep
    %setup -q -n ns%{V_dist}

%build

%install
    rm -rf $RPM_BUILD_ROOT
    %{l_shtool} mkdir -f -p -m 755 \
        $RPM_BUILD_ROOT%{l_prefix}/bin \
        $RPM_BUILD_ROOT%{l_prefix}/etc/ns4 \
        $RPM_BUILD_ROOT%{l_prefix}/share/ns4
    %{l_shtool} install -c -m 755 \
        -e 's;/usr/bin/perl;%{l_prefix}/bin/perl;' \
        -e 's;/etc/ns4/ns4.yaml;%{l_prefix}/etc/ns4/ns4.yaml;' \
        -e 's;/etc/ns4/cartridges.yaml;%{l_prefix}/etc/ns4/cartridges.yaml;' \
        ns4 $RPM_BUILD_ROOT%{l_prefix}/bin/
    %{l_shtool} install -c -m 644 \
        cfg/*.yaml $RPM_BUILD_ROOT%{l_prefix}/etc/ns4/
    %{l_shtool} install -c -m 644 \
        doc/*.pdf $RPM_BUILD_ROOT%{l_prefix}/share/ns4/
    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT \
        %{l_files_std} \
        '%config %{l_prefix}/etc/ns4/*' \
        '%doc %{l_prefix}/share/ns4/*'

%files -f files

%clean
    rm -rf $RPM_BUILD_ROOT

