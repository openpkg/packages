##
##  cwc.spec -- OpenPKG RPM Package Specification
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
Name:         cwc
Summary:      Cross-Word Compiler
URL:          http://www.mythic-beasts.com/~mark/software/cwc/
Vendor:       Lars Christensen, Mark Longair
Packager:     OpenPKG Foundation e.V.
Distribution: OpenPKG Community
Class:        EVAL
Group:        Algorithm
License:      GPL
Version:      1.0.2
Release:      20091015

#   list of sources
Source0:      http://mythic-beasts.com/~mark/software/cwc/cwc-%{version}.tar.gz
Source1:      ftp://ftp.cerias.purdue.edu/pub/dict/wordlists/computer/Jargon.gz
Source2:      http://www.freebsd.org/cgi/cvsweb.cgi/~checkout~/src/share/dict/web2
Source3:      http://www.freebsd.org/cgi/cvsweb.cgi/~checkout~/src/share/dict/web2a
Source4:      http://www.freebsd.org/cgi/cvsweb.cgi/~checkout~/src/share/dict/propernames
Patch0:       cwc.patch

#   build information
Prefix:       %{l_prefix}
BuildRoot:    %{l_buildroot}
BuildPreReq:  OpenPKG, openpkg >= 20060823, gcc, gcc::with_cxx = yes
PreReq:       OpenPKG, openpkg >= 20060823
AutoReq:      no
AutoReqProv:  no

%description
    cwc is the most badly packaged program in the OpenPKG world.

%track
    prog cwc = {
        version   = %{version}
        url       = http://www.mythic-beasts.com/~mark/software/cwc/
        regex     = cwc-(__VER__)\.tar\.gz
    }

%prep
    %setup -q
    %patch -p0

%build
    find . -name "*.orig" -print | xargs rm -f
    rm -f patterns/gmon.out
    cd src
    %{l_shtool} subst \
        -e 's;/usr/share/dict/words;%{l_prefix}/share/cwc/dict/jargon;' \
        main.hh
    %{l_make} %{l_mflags} \
        CPP="%{l_cxx}" \
        OPTIMIZE="%{l_cflags -O}" \
        cwc

%install
    rm -rf $RPM_BUILD_ROOT
    %{l_shtool} mkdir -f -p -m 755 \
        $RPM_BUILD_ROOT%{l_prefix}/bin \
        $RPM_BUILD_ROOT%{l_prefix}/man/man1 \
        $RPM_BUILD_ROOT%{l_prefix}/share/cwc/dict \
        $RPM_BUILD_ROOT%{l_prefix}/share/cwc/grid \
        $RPM_BUILD_ROOT%{l_prefix}/share/cwc/pattern
    %{l_shtool} install -c -s -m 755 \
        src/cwc $RPM_BUILD_ROOT%{l_prefix}/bin/
    %{l_shtool} install -c -m 644 \
        cwc.6 $RPM_BUILD_ROOT%{l_prefix}/man/man1/cwc.1
    %{l_gzip} -d -c %{SOURCE Jargon.gz} \
        >$RPM_BUILD_ROOT%{l_prefix}/share/cwc/dict/jargon
    cp %{SOURCE web2} \
        $RPM_BUILD_ROOT%{l_prefix}/share/cwc/dict/web2
    cp %{SOURCE web2a} \
        $RPM_BUILD_ROOT%{l_prefix}/share/cwc/dict/web2a
    cp %{SOURCE propernames} \
        $RPM_BUILD_ROOT%{l_prefix}/share/cwc/dict/propernames
    cp ggrids/* \
        $RPM_BUILD_ROOT%{l_prefix}/share/cwc/grid/
    cp patterns/* \
        $RPM_BUILD_ROOT%{l_prefix}/share/cwc/pattern/
    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT %{l_files_std}

%files -f files

%clean
    rm -rf $RPM_BUILD_ROOT

