##
##  pdfsam.spec -- OpenPKG RPM Package Specification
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
%define       V_opkg 3.3.7
%define       V_dist 3.3.7

#   package information
Name:         pdfsam
Summary:      PDF Split And Merge
URL:          http://www.pdfsam.org/
Vendor:       Andrea Vacondio
Packager:     OpenPKG Project
Distribution: OpenPKG Community
Class:        EVAL
Group:        Postscript
License:      GPL
Version:      %{V_opkg}
Release:      20200128

#   list of sources
Source0:      https://github.com/torakiki/pdfsam/releases/download/v%{version}/pdfsam-%{version}-bin.zip
Source1:      pdfsam.sh

#   build information
BuildPreReq:  OpenPKG, openpkg >= 20160101, infozip
PreReq:       OpenPKG, openpkg >= 20160101, java, JAVA-JDK

%description
    PDFSAM is a tool designed to split and merge PDF files. With its
    simple and intuitive interface you can split your PDF documents
    (into chapters, single pages, etc.); merge many PDF documents or
    subsections of them; extract sections of your document into a single
    PDF document and save and load your environment to automatize your
    recurrent jobs.

%track
    prog pdfsam = {
        version   = %{V_dist}
        url       = https://github.com/torakiki/pdfsam/releases
        regex     = pdfsam-(3\.\d+\.\d+)-bin\.zip
    }

%prep
    %setup -q -n pdfsam-%{V_dist}

%build

%install
    %{l_shtool} mkdir -f -p -m 755 \
        $RPM_BUILD_ROOT%{l_prefix}/bin \
        $RPM_BUILD_ROOT%{l_prefix}/lib/pdfsam
    %{l_shtool} install -c -m 644 \
        etc/* *.jar $RPM_BUILD_ROOT%{l_prefix}/lib/pdfsam/
    %{l_shtool} install -c -m 755 %{l_value -s -a} \
        %{SOURCE pdfsam.sh} $RPM_BUILD_ROOT%{l_prefix}/bin/pdfsam
    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT %{l_files_std}

%files -f files

%clean

