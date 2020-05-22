##
##  pdfminer.spec -- OpenPKG RPM Package Specification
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

#   package versions
%define       V_pdfminer_base  20200517
%define       V_pdfminer_snap  20200522
%define       V_python         3.8

#   package information
Name:         pdfminer
Summary:      PDF Mining
URL:          https://github.com/pdfminer/pdfminer.six
Vendor:       Yusuke Shinyama
Packager:     OpenPKG Project
Distribution: OpenPKG Community
Class:        EVAL
Group:        Typesetting
License:      MIT
Version:      %{V_pdfminer_base}.%{V_pdfminer_snap}
Release:      20200522

#   list of sources
Source0:      http://download.openpkg.org/components/versioned/pdfminer/pdfminer-%{V_pdfminer_snap}.tar.xz

#   build information
BuildPreReq:  OpenPKG, openpkg >= 20160101
PreReq:       OpenPKG, openpkg >= 20160101
BuildPreReq:  python, python-setup
PreReq:       python

%description
    PDFMiner is a tool for extracting information from PDF documents.
    It's pdf2txt(1) command line tool can extract text from PDF files.

%track
    prog pdfminer:base = {
        version   = %{V_pdfminer_base}
        url       = https://pypi.org/project/pdfminer.six/
        regex     = pdfminer_core-(__VER__)\.tar\.gz
    }
    prog pdfminer:snap = {
        version   = %{V_pdfminer_snap}
        url       = http://download.openpkg.org/components/versioned/pdfminer/
        regex     = pdfminer-(__VER__)\.tar\.xz
    }

%prep
    %setup -q -n pdfminer

%build

%install
    #   install package
    export HOME=`pwd`
    %{l_prefix}/bin/python -m pip \
        install \
        --root=$RPM_BUILD_ROOT \
        --prefix=%{l_prefix}/lib/pdfminer \
        --isolated \
        --ignore-installed \
        --no-warn-script-location \
        *

    #   provide executable wrapper
    %{l_shtool} mkdir -f -p -m 755 \
        $RPM_BUILD_ROOT%{l_prefix}/bin
    (   echo "#!/bin/sh"
        echo "PATH=\"%{l_prefix}/bin:%{l_prefix}/lib/pdfminer/bin:\$PATH\""
        echo "export PATH"
        echo "PYTHONPATH=\"%{l_prefix}/lib/pdfminer/lib/python%{V_python}/site-packages:%{l_prefix}/lib/python/site-packages\""
        echo "export PYTHONPATH"
        echo "exec %{l_prefix}/lib/pdfminer/bin/pdf2txt.py \${1+\"\$@\"}"
    ) >$RPM_BUILD_ROOT%{l_prefix}/bin/pdf2txt
    chmod a+x $RPM_BUILD_ROOT%{l_prefix}/bin/pdf2txt
    %{l_shtool} mkdir -f -p -m 755 \
        $RPM_BUILD_ROOT%{l_prefix}/bin
    (   echo "#!/bin/sh"
        echo "PATH=\"%{l_prefix}/bin:%{l_prefix}/lib/pdfminer/bin:\$PATH\""
        echo "export PATH"
        echo "PYTHONPATH=\"%{l_prefix}/lib/pdfminer/lib/python%{V_python}/site-packages:%{l_prefix}/lib/python/site-packages\""
        echo "export PYTHONPATH"
        echo "exec %{l_prefix}/lib/pdfminer/bin/dumppdf.py \${1+\"\$@\"}"
    ) >$RPM_BUILD_ROOT%{l_prefix}/bin/dumppdf
    chmod a+x $RPM_BUILD_ROOT%{l_prefix}/bin/dumppdf

    #   determine installation files
    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT %{l_files_std}

%files -f files

%clean

