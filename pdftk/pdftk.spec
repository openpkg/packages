##
##  pdftk.spec -- OpenPKG RPM Package Specification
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

#   package information
Name:         pdftk
Summary:      PDF Toolkit
URL:          https://gitlab.com/pdftk-java/
Vendor:       Sid Steward et al.
Packager:     OpenPKG Project
Distribution: OpenPKG Community
Class:        EVAL
Group:        Postscript
License:      GPL
Version:      3.0.10
Release:      20200418

#   list of sources
Source0:      http://download.openpkg.org/components/versioned/pdftk/pdftk-all-%{version}.jar
Source1:      http://download.openpkg.org/components/versioned/pdftk/pdftk-%{version}.man
Source2:      pdftk.sh

#   build information
BuildPreReq:  OpenPKG, openpkg >= 20160101
PreReq:       OpenPKG, openpkg >= 20160101, java, JAVA-JDK

%description
    PDFTk is a toolkit for manipulating PDF files. It can merge PDF
    Documents, split PDF pages into a new document, decrypt input as
    necessary (password required), encrypt output as desired, fill
    PDF forms with FDF data and/or flatten forms, apply a background
    watermark, report on PDF metrics such as metadata, bookmarks, and
    page labelsm zpdate PDF metadata, attach files to PDF pages or the
    PDF document, unpack PDF attachments, burst a PDF document into
    single pages, uncompress and re-compress page streams, and repair
    corrupted PDF (where possible). This is the plain Java port of the
    original (C++/Java based) PDFTk.

%track
    prog pdftk:release = {
        version   = %{version}
        url       = https://gitlab.com/pdftk-java/pdftk/-/tags
        regex     = v(\d+\.\d+\.\d+)
    }
    prog pdftk:snapshot = {
        version   = %{version}
        url       = http://download.openpkg.org/components/versioned/pdftk/
        regex     = pdftk-all-(__VER__)\.jar
    }

%prep
    %setup -q -c

%build

%install
    %{l_shtool} mkdir -f -p -m 755 \
         $RPM_BUILD_ROOT%{l_prefix}/bin \
         $RPM_BUILD_ROOT%{l_prefix}/lib/pdftk \
         $RPM_BUILD_ROOT%{l_prefix}/man/man1
    %{l_shtool} install -c -m 755 %{l_value -s -a} \
         %{SOURCE pdftk.sh} \
         $RPM_BUILD_ROOT%{l_prefix}/bin/pdftk
    %{l_shtool} install -c -m 644 \
         %{SOURCE pdftk-all-%{version}.jar} \
         $RPM_BUILD_ROOT%{l_prefix}/lib/pdftk/pdftk-all.jar
    %{l_shtool} install -c -m 644 \
         %{SOURCE pdftk-%{version}.man} \
         $RPM_BUILD_ROOT%{l_prefix}/man/man1/pdftk.1
    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT %{l_files_std}

%files -f files

%clean

