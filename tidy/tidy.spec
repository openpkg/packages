##
##  tidy.spec -- OpenPKG RPM Package Specification
##  Copyright (c) 2000-2007 OpenPKG Foundation e.V. <http://openpkg.net/>
##  Copyright (c) 2000-2007 Ralf S. Engelschall <http://engelschall.com/>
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
%define       V_opkg 20051026
%define       V_src  051026
%define       V_doc  051020
%define       V_perl 1.06

#   package information
Name:         tidy
Summary:      HTML Tidy
URL:          http://tidy.sourceforge.net/
Vendor:       Dave Raggett
Packager:     OpenPKG Foundation e.V.
Distribution: OpenPKG Community
Class:        PLUS
Group:        HTML
License:      GPL
Version:      %{V_opkg}
Release:      20061013

#   package options
%option       with_perl  no

#   list of sources
Source0:      http://tidy.sourceforge.net/src/tidy_src_%{V_src}.tgz
Source1:      http://tidy.sourceforge.net/docs/tidy_docs_%{V_doc}.tgz
Source2:      http://www.cpan.org/modules/by-module/HTML/HTML-Tidy-%{V_perl}.tar.gz
Patch0:       tidy.patch

#   build information
Prefix:       %{l_prefix}
BuildRoot:    %{l_buildroot}
BuildPreReq:  OpenPKG, openpkg >= 20040130, gcc, make, libxslt
PreReq:       OpenPKG, openpkg >= 20040130
%if "%{with_perl}" == "yes"
BuildPreReq:  perl, perl-openpkg
PreReq:       perl
%endif
AutoReq:      no
AutoReqProv:  no

%description
    This is a HTML/XHTML markup code cleaning tool.

%track
    prog tidy:src = {
        version   = %{V_src}
        url       = http://tidy.sourceforge.net/src/
        regex     = tidy_src_(__VER__)\.tgz
    }
    prog tidy:doc = {
        version   = %{V_doc}
        url       = http://tidy.sourceforge.net/docs/
        regex     = tidy_docs_(__VER__)\.tgz
    }
    prog tidy:perl = {
        version   = %{V_perl}
        url       = http://www.cpan.org/modules/by-module/HTML/
        regex     = HTML-Tidy-(__VER__)\.tar\.gz
    }

%prep
    %setup -q -n tidy
    %setup -q -n tidy -T -D -a 1
%if "%{with_perl}" == "yes"
    %setup -q -n tidy -T -D -a 2
%endif
    %patch -p0

%build
    ( cd build/gmake
      %{l_make} %{l_mflags} \
          CC="%{l_cc} %{l_cflags -O}"
    ) || exit $?
    ( cd tidy/htmldoc
      ../../bin/tidy -xml-help   >tidy.xml
      ../../bin/tidy -xml-config >tidy-config.xml
      %{l_prefix}/bin/xsltproc tidy1.xsl tidy.xml >tidy.1
    ) || exit $?
%if "%{with_perl}" == "yes"
    %{l_shtool} subst \
        -e "s;-L/sw/lib;-L`pwd`/../tidy/lib;" \
        -e "s;-I/usr/include/tidy;-I`pwd`/../tidy/include;" \
        HTML-Tidy-%{V_perl}/Makefile.PL
    %{l_prefix}/bin/perl-openpkg prepare
    %{l_prefix}/bin/perl-openpkg -d HTML-Tidy-%{V_perl} configure build
%endif

%install
    rm -rf $RPM_BUILD_ROOT
    %{l_shtool} mkdir -f -p -m 755 \
        $RPM_BUILD_ROOT%{l_prefix}/bin \
        $RPM_BUILD_ROOT%{l_prefix}/include/tidy \
        $RPM_BUILD_ROOT%{l_prefix}/lib \
        $RPM_BUILD_ROOT%{l_prefix}/man/man1
    %{l_shtool} install -c -s -m 755 \
        bin/tidy $RPM_BUILD_ROOT%{l_prefix}/bin/
    %{l_shtool} install -c -m 644 \
        lib/libtidy.a $RPM_BUILD_ROOT%{l_prefix}/lib/
    %{l_shtool} install -c -m 644 \
        include/*.h $RPM_BUILD_ROOT%{l_prefix}/include/tidy/
    %{l_shtool} install -c -m 644 \
        tidy/htmldoc/tidy.1 $RPM_BUILD_ROOT%{l_prefix}/man/man1/
%if "%{with_perl}" == "yes"
    %{l_prefix}/bin/perl-openpkg -d HTML-Tidy-%{V_perl} install
    %{l_prefix}/bin/perl-openpkg -F perl-openpkg-files fixate cleanup
%else
    >perl-openpkg-files
%endif
    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT \
        %{l_files_std} `cat perl-openpkg-files`

%files -f files

%clean
    rm -rf $RPM_BUILD_ROOT

