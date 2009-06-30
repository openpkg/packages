##
##  pdfsam.spec -- OpenPKG RPM Package Specification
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
%define       V_opkg 2.0.0
%define       V_dist 2.0.0-beta

#   package information
Name:         pdfsam
Summary:      PDF Split And Merge
URL:          http://www.pdfsam.org/
Vendor:       Andrea Vacondio
Packager:     OpenPKG Foundation e.V.
Distribution: OpenPKG Community
Class:        EVAL
Group:        Postscript
License:      GPL
Version:      %{V_opkg}
Release:      20090608

#   list of sources
Source0:      http://switch.dl.sourceforge.net/pdfsam/pdfsam-%{V_dist}-out.zip
Source1:      pdfsam.sh

#   build information
Prefix:       %{l_prefix}
BuildRoot:    %{l_buildroot}
BuildPreReq:  OpenPKG, openpkg >= 20060823, infozip
PreReq:       OpenPKG, openpkg >= 20060823, java, JAVA-JDK
AutoReq:      no
AutoReqProv:  no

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
        url       = http://sourceforge.net/projects/pdfsam/files/
        regex     = pdfsam-(__VER__)-out\.zip
    }

%prep
    %setup -q -T -c
    unzip -q -x %{SOURCE0}

%build

%install
    rm -rf $RPM_BUILD_ROOT
    %{l_shtool} mkdir -f -p -m 755 \
        $RPM_BUILD_ROOT%{l_prefix}/bin \
        $RPM_BUILD_ROOT%{l_prefix}/lib/pdfsam
    %{l_shtool} install -c -m 644 \
        *.jar lib/*.jar $RPM_BUILD_ROOT%{l_prefix}/lib/pdfsam/
    %{l_shtool} install -c -m 755 %{l_value -s -a} \
        %{SOURCE pdfsam.sh} $RPM_BUILD_ROOT%{l_prefix}/bin/pdfsam
    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT %{l_files_std}

%files -f files

%clean
    rm -rf $RPM_BUILD_ROOT

