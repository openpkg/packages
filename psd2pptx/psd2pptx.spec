##
##  psd2pptx.spec -- OpenPKG RPM Package Specification
##  Copyright (c) 2000-2023 OpenPKG Project <http://openpkg.org/>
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
%define       V_psd2pptx      1.0.3
%define       V_psd2pptx_snap 20220326

#   package information
Name:         psd2pptx
Summary:      Photoshop (PSD) to Powerpoint (PPTX) Conversion
URL:          https://github.com/rse/psd2pptx
Vendor:       Dr. Ralf S. Engelschall
Packager:     OpenPKG Project
Distribution: OpenPKG Community
Class:        EVAL
Group:        Print
License:      MIT
Version:      %{V_psd2pptx}
Release:      20220326

#   list of sources
Source0:      http://download.openpkg.org/components/versioned/psd2pptx/psd2pptx-%{V_psd2pptx}-%{V_psd2pptx_snap}.tar.xz
Source1:      psd2pptx.sh

#   build information
BuildPreReq:  OpenPKG, openpkg >= 20160101, node-openpkg
PreReq:       OpenPKG, openpkg >= 20160101, node

%description
    Utility for converting the layers of a Photoshop (PSD) graphics
    file into slides of a Powerpoint (PPTX) presentation. The intention
    is to hand-draw the slides as individual transparent layers in an
    application like Procreate (on the iPad) and convert the layers into
    flattened slides for regular presentation via PowerPoint.

%track
    prog psd2pptx = {
        version   = %{version}
        url       = https://github.com/rse/node-psd2pptx/releases
        regex     = (\d+\.\d+\.\d+)\.tar\.gz
    }

%prep
    %setup -q -c

%build
    %{l_prefix}/bin/node-openpkg squeeze

%install
    %{l_shtool} mkdir -f -p -m 755 \
        $RPM_BUILD_ROOT%{l_prefix}/bin \
        $RPM_BUILD_ROOT%{l_prefix}/lib/psd2pptx
    %{l_shtool} install -c -m 755 %{l_value -s -a} \
        %{SOURCE psd2pptx.sh} \
        $RPM_BUILD_ROOT%{l_prefix}/bin/psd2pptx
    %{l_prefix}/bin/node-openpkg install \
        %{l_prefix}/lib/psd2pptx/
    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT %{l_files_std}

%files -f files

%clean

