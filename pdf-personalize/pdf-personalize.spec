##
##  pdf-personalize.spec -- OpenPKG RPM Package Specification
##  Copyright (c) 2000-2020 OpenPKG Project <http://openpkg.org/>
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
%define       V_pdf_personalize      0.9.1
%define       V_pdf_personalize_snap 20200127

#   package information
Name:         pdf-personalize
Summary:      Personalize PDF with Overlays and Encryption
URL:          https://github.com/rse/pdf-personalize
Vendor:       Dr. Ralf S. Engelschall
Packager:     OpenPKG Project
Distribution: OpenPKG Community
Class:        EVAL
Group:        Print
License:      MIT
Version:      %{V_pdf_personalize}
Release:      20200127

#   list of sources
Source0:      http://download.openpkg.org/components/versioned/pdf-personalize/pdf-personalize-%{V_pdf_personalize}-%{V_pdf_personalize_snap}.tar.xz
Source1:      pdf-personalize.sh

#   build information
BuildPreReq:  OpenPKG, openpkg >= 20160101, node-openpkg
PreReq:       OpenPKG, openpkg >= 20160101, node
BuildPreReq:  prince
PreReq:       prince

%description
    This is a small utility for personalizing a PDF document by adding
    a prominent personal overlay information to each page and/or by
    encrypting the PDF with a personal password. This way the chance of
    being spread widely can be reduced for a medium-sensible document.

%track
    prog pdf-personalize = {
        version   = %{version}
        url       = https://github.com/rse/pdf-personalize/releases
        regex     = (\d+\.\d+\.\d+)\.tar\.gz
    }

%prep
    %setup -q -c

%build
    %{l_prefix}/bin/node-openpkg squeeze

%install
    %{l_shtool} mkdir -f -p -m 755 \
        $RPM_BUILD_ROOT%{l_prefix}/bin \
        $RPM_BUILD_ROOT%{l_prefix}/lib/pdf-personalize
    %{l_shtool} install -c -m 755 %{l_value -s -a} \
        %{SOURCE pdf-personalize.sh} \
        $RPM_BUILD_ROOT%{l_prefix}/bin/pdf-personalize
    %{l_prefix}/bin/node-openpkg install \
        %{l_prefix}/lib/pdf-personalize/
    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT %{l_files_std}

%files -f files

%clean

