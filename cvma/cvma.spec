##
##  cvma.spec -- OpenPKG RPM Package Specification
##  Copyright (c) 2000-2024 OpenPKG Project <http://openpkg.org/>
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
%define       V_cvma      0.9.5
%define       V_cvma_snap 20201018

#   package information
Name:         cvma
Summary:      Computer Vision Marker (CVMA)
URL:          https://github.com/rse/cvma
Vendor:       Dr. Ralf S. Engelschall
Packager:     OpenPKG Project
Distribution: OpenPKG Community
Class:        EVAL
Group:        Graphics
License:      MIT
Version:      %{V_cvma}
Release:      20201018

#   list of sources
Source0:      http://download.openpkg.org/components/versioned/cvma/cvma-%{V_cvma}-%{V_cvma_snap}.tar.gz
Source1:      cvma.sh

#   build information
BuildPreReq:  OpenPKG, openpkg >= 20160101, node-openpkg
PreReq:       OpenPKG, openpkg >= 20160101, node

%description
   This is a small Command-Line Interface (CLI) for rendering and
   recognizing marker tags for Computer Vision (CV).

%track
    prog cvma = {
        version   = %{V_cvma}-%{V_cvma_snap}
        url       = http://download.openpkg.org/components/versioned/cvma/
        regex     = cvma-(__VER__)\.tar\.gz
    }

%prep
    %setup -q -c

%build
    %{l_prefix}/bin/node-openpkg squeeze -n "default:safe"
    rm -f "node_modules/jimp/fonts/open-sans/Apache License.txt"
    rm -f "node_modules/svgdom/fonts/Apache License.txt"
    rm -f "node_modules/@jimp/plugin-print/fonts/open-sans/Apache License.txt"

%install
    %{l_shtool} mkdir -f -p -m 755 \
        $RPM_BUILD_ROOT%{l_prefix}/bin \
        $RPM_BUILD_ROOT%{l_prefix}/lib/cvma
    %{l_shtool} install -c -m 755 %{l_value -s -a} \
        %{SOURCE cvma.sh} \
        $RPM_BUILD_ROOT%{l_prefix}/bin/cvma
    %{l_prefix}/bin/node-openpkg install \
        %{l_prefix}/lib/cvma/
    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT %{l_files_std}

%files -f files

%clean

