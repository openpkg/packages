##
##  gmime.spec -- OpenPKG RPM Package Specification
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

#   FIXME: cs: according to the changelog of gmime 2.11 license has been
#   changed to LGPLv2 but this change isn't reflected in various other
#   sources like the COPYING file. Contacted vendor for clarification.

#   package version
%define       V_major  2.2
%define       V_minor  11
%define       V_perl   1.6

#   package information
Name:         gmime
Summary:      MIME Toolkit
URL:          http://spruce.sourceforge.net/gmime/
Vendor:       Jeffrey Stedfast
Packager:     OpenPKG Foundation e.V.
Distribution: OpenPKG Community
Class:        PLUS
Group:        Libraries
License:      GPL
Version:      %{V_major}.%{V_minor}
Release:      20071115

#   package options
%option       with_perl  no

#   list of sources
Source0:      http://spruce.sourceforge.net/gmime/sources/v%{V_major}/gmime-%{version}.tar.gz
Source1:      http://www.cpan.org/modules/by-module/MIME/MIME-Fast-%{V_perl}.tar.gz
Patch0:       gmime.patch

#   build information
Prefix:       %{l_prefix}
BuildRoot:    %{l_buildroot}
BuildPreReq:  OpenPKG, openpkg >= 20040130, gcc, make, pkgconfig
PreReq:       OpenPKG, openpkg >= 20040130
BuildPreReq:  glib2, libiconv, zlib
PreReq:       glib2, libiconv, zlib
%if "%{with_perl}" == "yes"
BuildPreReq:  perl, perl-openpkg
PreReq:       perl
%endif
AutoReq:      no
AutoReqProv:  no

%description
    The GMime suite provides a core library and set of utilities which
    may be used for the creation and parsing of messages using the
    Multipurpose Internet Mail Extension (MIME).

%track
    prog gmime = {
        version   = %{version}
        url       = http://spruce.sourceforge.net/gmime/sources/
        regex     = (v\d+\.\d+)
        url       = http://spruce.sourceforge.net/gmime/sources/__NEWVER__/
        regex     = gmime-(__VER__)\.tar\.gz
    }
    prog gmime:MIME-Fast = {
        version   = %{V_perl}
        url       = http://www.cpan.org/modules/by-module/MIME/
        regex     = MIME-Fast-(__VER__)\.tar\.gz
    }

%prep
    %setup -q
    %setup -q -D -T -a 1
    %patch -p0

%build
    %{l_shtool} subst %{l_value -s -a} \
        MIME-Fast-%{V_perl}/Makefile.PL
    CC="%{l_cc}" \
    CFLAGS="%{l_cflags -O}" \
    CPPFLAGS="%{l_cppflags}" \
    LDFLAGS="%{l_ldflags}" \
    GREP="grep" \
    ./configure \
        --prefix=%{l_prefix} \
        --datadir=%{l_prefix}/share/gmime \
        --with-glib-prefix=%{l_prefix} \
        --with-libiconv-prefix=%{l_prefix} \
        --disable-gtk-doc \
        --disable-mono \
        --disable-shared
    %{l_make} %{l_mflags -O}
%if "%{with_perl}" == "yes"
    %{l_prefix}/bin/perl-openpkg prepare
    %{l_prefix}/bin/perl-openpkg -d MIME-Fast-%{V_perl} configure build
%endif

%install
    rm -rf $RPM_BUILD_ROOT
    %{l_make} %{l_mflags} install \
        prefix=$RPM_BUILD_ROOT%{l_prefix} \
        exec_prefix=$RPM_BUILD_ROOT%{l_prefix} \
        datadir=$RPM_BUILD_ROOT%{l_prefix}/share/gmime
%if "%{with_perl}" == "yes"
    %{l_prefix}/bin/perl-openpkg -d MIME-Fast-%{V_perl} install
    %{l_prefix}/bin/perl-openpkg -F perl-openpkg-files fixate cleanup
%else
    >perl-openpkg-files
%endif
    rm -f $RPM_BUILD_ROOT%{l_prefix}/bin/uu*
    rm -rf $RPM_BUILD_ROOT%{l_prefix}/share/gmime
    mv $RPM_BUILD_ROOT%{l_prefix}/include/gmime-*/gmime \
       $RPM_BUILD_ROOT%{l_prefix}/include/gmime
    rm -rf $RPM_BUILD_ROOT%{l_prefix}/include/gmime-*
    %{l_shtool} subst \
        -e 's;/include/gmime-[0-9.]*;/include;g' \
        $RPM_BUILD_ROOT%{l_prefix}/bin/gmime-config
    %{l_shtool} subst \
        -e 's;includedir}/gmime-[0-9.]*;includedir};g' \
        $RPM_BUILD_ROOT%{l_prefix}/lib/pkgconfig/gmime*.pc
    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT \
        %{l_files_std} `cat perl-openpkg-files`

%files -f files

%clean
    rm -rf $RPM_BUILD_ROOT

