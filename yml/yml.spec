##
##  yml.spec -- OpenPKG RPM Package Specification
##  Copyright (c) 2000-2008 OpenPKG Foundation e.V. <http://openpkg.net/>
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
Name:         yml
Summary:      Alternative XML Syntax
URL:          http://fdik.org/yml/
Vendor:       Volker Birk
Packager:     OpenPKG Foundation e.V.
Distribution: OpenPKG Community
Class:        EVAL
Group:        XML
License:      GPL
Version:      1.3.2
Release:      20080830

#   list of sources
Source0:      http://fdik.org/yml/yml-%{version}.tar.bz2

#   build information
Prefix:       %{l_prefix}
BuildRoot:    %{l_buildroot}
BuildPreReq:  OpenPKG, openpkg >= 20060823
PreReq:       OpenPKG, openpkg >= 20060823, python, xmlstarlet, libxslt, mktemp
AutoReq:      no
AutoReqProv:  no

%description
    Any time a formal language is created for computing, a compromise
    has to be found: whether the language is perfect for the computer
    but terrible for the human or vice versa. XML is very good for the
    computer only. An Y language specified in YML allows one to specifiy
    the same information as in XML, but in a more human-friendly syntax.

%track
    prog yml = {
        version   = %{version}
        url       = http://fdik.org/yml/
        regex     = yml-(__VER__)\.tar\.bz2
    }

%prep
    %setup -q -c

%build

%install
    rm -rf $RPM_BUILD_ROOT
    %{l_shtool} mkdir -f -p -m 755 \
        $RPM_BUILD_ROOT%{l_prefix}/bin \
        $RPM_BUILD_ROOT%{l_prefix}/lib/yml
    %{l_shtool} install -c -m 755 \
        -e 's;/var/www/www.fdik.org/yml;%{l_prefix}/lib/yml;g' \
        -e 's;python;%{l_prefix}/bin/python;g' \
        -e 's;xmlstarlet;%{l_prefix}/bin/xmlstarlet;g' \
        -e 's;xsltproc;%{l_prefix}/bin/xsltproc;g' \
        -e 's;mktemp;%{l_prefix}/bin/mktemp;g' \
        yml ysltproc $RPM_BUILD_ROOT%{l_prefix}/bin/
    %{l_shtool} install -c -m 644 \
        *.py *.yml *.ysl $RPM_BUILD_ROOT%{l_prefix}/lib/yml/
    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT %{l_files_std}

%files -f files

%clean
    rm -rf $RPM_BUILD_ROOT

