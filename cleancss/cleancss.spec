##
##  cleancss.spec -- OpenPKG RPM Package Specification
##  Copyright (c) 2000-2015 OpenPKG Foundation e.V. <http://openpkg.net/>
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
%define       V_cleancss      3.4.1
%define       V_cleancss_snap 20150904

#   package information
Name:         cleancss
Summary:      CSS Compressor
URL:          https://github.com/jakubpawlowicz/clean-css
Vendor:       Jakub Pawlowicz
Packager:     OpenPKG Foundation e.V.
Distribution: OpenPKG Community
Class:        EVAL
Group:        Language
License:      MIT
Version:      %{V_cleancss}
Release:      20150904

#   list of sources
Source0:      http://download.openpkg.org/components/versioned/cleancss/cleancss-%{V_cleancss}-%{V_cleancss_snap}.tar.gz
Source1:      cleancss.sh

#   build information
BuildPreReq:  OpenPKG, openpkg >= 20140101
PreReq:       OpenPKG, openpkg >= 20140101, node

%description
    Clean-CSS is a fast and efficient Node.js library and tool for
    minifying CSS files.

%track
    prog cleancss = {
        version   = %{version}
        url       = https://github.com/jakubpawlowicz/clean-css/releases
        regex     = v(\d+\.\d+\.d+)
    }

%prep
    %setup -q -c

%build

%install
    %{l_shtool} mkdir -f -p -m 755 \
        $RPM_BUILD_ROOT%{l_prefix}/bin \
        $RPM_BUILD_ROOT%{l_prefix}/lib/cleancss
    %{l_shtool} install -c -m 755 %{l_value -s -a} \
        %{SOURCE cleancss.sh} \
        $RPM_BUILD_ROOT%{l_prefix}/bin/cleancss
    cp -rp \
        node_modules/clean-css/package.json \
        node_modules/clean-css/index.js \
        node_modules/clean-css/bin \
        node_modules/clean-css/lib \
        node_modules/clean-css/node_modules \
        $RPM_BUILD_ROOT%{l_prefix}/lib/cleancss/
    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT %{l_files_std}

%files -f files

%clean

