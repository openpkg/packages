##
##  pdf2svg.spec -- OpenPKG RPM Package Specification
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

#   package information
Name:         pdf2svg
Summary:      PDF to SVG Conversion Tool
URL:          http://www.cityinthesky.co.uk/pdf2svg.html
Vendor:       David Barton et al.
Packager:     OpenPKG Foundation e.V.
Distribution: OpenPKG Community
Class:        EVAL
Group:        Typesetting
License:      GPL
Version:      0.2.1
Release:      20100506

#   list of sources
Source0:      http://www.cityinthesky.co.uk/files/pdf2svg-%{version}.tar.gz
Source1:      pdf2svg.c
Source2:      pdf2svg.mk
Source3:      pdf2svg.1

#   build information
BuildPreReq:  OpenPKG, openpkg >= 20100101, gcc, gcc::with_cxx = yes
PreReq:       OpenPKG, openpkg >= 20100101
BuildPreReq:  poppler, glib2, cairo
PreReq:       poppler, glib2, cairo

%description
    This is a small utility to convert Portable Document Format (PDF)
    files to Scalable Vector Graphics (SVG) files. It is based on the
    Poppler PDF rendering engine.

%track
    prog pdf2svg = {
        version   = %{version}
        url       = http://www.cityinthesky.co.uk/pdf2svg.html
        regex     = pdf2svg-(__VER__)\.tar\.gz
    }

%prep
    %setup -q

%build
    cp %{SOURCE pdf2svg.c} .
    cp %{SOURCE pdf2svg.mk} Makefile
    %{l_make} %{l_mflags} \
         PREFIX="%{l_prefix}" \
         CC="%{l_cc} %{l_cflags -O}"

%install
    %{l_shtool} mkdir -f -p -m 755 \
        $RPM_BUILD_ROOT%{l_prefix}/bin \
        $RPM_BUILD_ROOT%{l_prefix}/man/man1
    %{l_shtool} install -c -s -m 755 \
        pdf2svg $RPM_BUILD_ROOT%{l_prefix}/bin/
    %{l_shtool} install -c -m 644 \
        %{SOURCE pdf2svg.1} $RPM_BUILD_ROOT%{l_prefix}/man/man1/
    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT %{l_files_std}

%files -f files

%clean

