##
##  webalizer.spec -- OpenPKG RPM Package Specification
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
%define       V_real  2.21-02
%define       V_here  2.21.02

#   package information
Name:         webalizer
Summary:      Graphical Web Statistics Program
URL:          http://www.mrunix.net/webalizer/
Vendor:       Bradford L. Barrett
Packager:     OpenPKG Foundation e.V.
Distribution: OpenPKG Community
Class:        PLUS
Group:        Logfile
License:      GPL
Version:      %{V_here}
Release:      20090115

#   package options
%option       with_dns       no

#   list of sources
Source0:      ftp://ftp.mrunix.net/pub/webalizer/webalizer-%{V_real}-src.tgz

#   build information
Prefix:       %{l_prefix}
BuildRoot:    %{l_buildroot}
BuildPreReq:  OpenPKG, openpkg >= 20040130
PreReq:       OpenPKG, openpkg >= 20040130
BuildPreReq:  gd, png, zlib, bzip2, db >= 4.1.24
PreReq:       gd, png, zlib, bzip2, db >= 4.1.24
%if "%{with_dns}" == "yes"
BuildPreReq:  db::with_compat = yes
PreReq:       db::with_compat = yes
%endif
AutoReq:      no
AutoReqProv:  no

%description
    The Webalizer is a fast, free web server log file analysis program.
    It produces highly detailed, easily configurable usage reports in
    HTML format, for viewing with a standard web browser.

%track
    prog webalizer = {
        version   = %{V_real}
        url       = ftp://ftp.mrunix.net/pub/webalizer/
        regex     = webalizer-(__VER__)-src\.tgz
    }

%prep
    %setup -q -n webalizer-%{V_real}

%build
    CC="%{l_cc}" \
    CFLAGS="%{l_cflags -O}" \
    CPPFLAGS="%{l_cppflags} -DHAVE_DB_185_H" \
    ./configure \
        --prefix=%{l_prefix} \
%if "%{with_dns}" == "yes"
        --enable-dns \
%endif
        --enable-bz2 \
        --with-bz2lib=%{l_prefix}/lib \
        --with-bz2=%{l_prefix}/include \
        --with-etcdir=%{l_prefix}/etc/webalizer \
        --with-gdlib=%{l_prefix}/lib \
        --with-gd=%{l_prefix}/include \
        --with-z-inc=%{l_prefix}/include \
        --with-zlib=%{l_prefix}/lib \
        --with-png-inc=%{l_prefix}/include \
        --with-png=%{l_prefix}/lib \
        --with-db=%{l_prefix}/include \
        --with-dblib=%{l_prefix}/lib
    %{l_make} %{l_mflags -O}

%install
    rm -rf $RPM_BUILD_ROOT
    %{l_shtool} mkdir -f -p -m 755 \
        $RPM_BUILD_ROOT%{l_prefix}/bin \
        $RPM_BUILD_ROOT%{l_prefix}/man/man1 \
        $RPM_BUILD_ROOT%{l_prefix}/etc/webalizer
    %{l_shtool} install -c -s -m 755 \
        webalizer $RPM_BUILD_ROOT%{l_prefix}/bin/
    %{l_shtool} install -c -m 644 \
        webalizer.1 $RPM_BUILD_ROOT%{l_prefix}/man/man1/
    %{l_shtool} install -c -m 644 \
        sample.conf $RPM_BUILD_ROOT%{l_prefix}/etc/webalizer/webalizer.conf
    ln $RPM_BUILD_ROOT%{l_prefix}/bin/webalizer \
       $RPM_BUILD_ROOT%{l_prefix}/bin/webazolver
    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT %{l_files_std}

%files -f files

%clean
    rm -rf $RPM_BUILD_ROOT

