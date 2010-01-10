##
##  equinox.spec -- OpenPKG RPM Package Specification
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
%define       V_opkg 3.5.1
%define       V_dist R-3.5.1-200909170800

#   package information
Name:         equinox
Summary:      OSGi R4 Framework
URL:          http://www.eclipse.org/equinox/
Vendor:       IBM, Eclipse
Packager:     OpenPKG Foundation e.V.
Distribution: OpenPKG Community
Class:        EVAL
Group:        Libraries
License:      EPL
Version:      %{V_opkg}
Release:      20100110

#   list of sources
Source0:      http://download.eclipse.org/equinox/drops/%{V_dist}/equinox-SDK-%{V_opkg}.zip
Source1:      equinox.sh

#   build information
Prefix:       %{l_prefix}
BuildRoot:    %{l_buildroot}
BuildPreReq:  OpenPKG, openpkg >= 20060823, infozip
PreReq:       OpenPKG, openpkg >= 20060823, java, JAVA-JDK
AutoReq:      no
AutoReqProv:  no

%description
    Eclipse Equinox is an implementation of the OSGi R4 Core Framework
    Specification, a set of bundles that implement various optional OSGi
    Services and other infrastructure for running OSGi-based systems.

%track
    prog equinox = {
        version   = %{V_opkg}
        url       = http://download.eclipse.org/equinox/
        regex     = equinox-SDK-(__VER__)\.zip
    }

%prep
    %setup -q -T -c
    unzip -q -x %{SOURCE0}

%build

%install
    rm -rf $RPM_BUILD_ROOT
    %{l_shtool} mkdir -f -p -m 755 \
        $RPM_BUILD_ROOT%{l_prefix}/bin \
        $RPM_BUILD_ROOT%{l_prefix}/libexec/equinox/plugins \
        $RPM_BUILD_ROOT%{l_prefix}/libexec/equinox/features
    %{l_shtool} install -c -m 755 %{l_value -s -a} \
        %{SOURCE equinox.sh} $RPM_BUILD_ROOT%{l_prefix}/bin/equinox
    %{l_shtool} install -c -m 644 \
        plugins/*.jar $RPM_BUILD_ROOT%{l_prefix}/libexec/equinox/plugins/
    %{l_shtool} install -c -m 644 \
        features/*.jar $RPM_BUILD_ROOT%{l_prefix}/libexec/equinox/features/
    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT %{l_files_std}

%files -f files

%clean
    rm -rf $RPM_BUILD_ROOT

