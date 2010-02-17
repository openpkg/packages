##
##  dos2unix.spec -- OpenPKG RPM Package Specification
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

#   package version
%define       V_dos2unix 5.0
%define       V_unix2dos 4.1.2

#   package information
Name:         dos2unix
Summary:      DOS/MAC to UNUIX Text File Format Converter
URL:          http://www.gnu.org/software/recode/
Vendor:       Benjamin Lin, Erwin Waterlander
Packager:     OpenPKG Foundation e.V.
Distribution: OpenPKG Community
Class:        BASE
Group:        Charset
License:      GPL
Version:      5.0
Release:      20100217

#   list of sources
Source0:      http://www.xs4all.nl/~waterlan/dos2unix/dos2unix-%{V_dos2unix}.tar.gz
Source1:      http://www.xs4all.nl/~waterlan/unix2dos/unix2dos-%{V_unix2dos}.tar.gz
Patch0:       dos2unix.patch

#   build information
Prefix:       %{l_prefix}
BuildRoot:    %{l_buildroot}
BuildPreReq:  OpenPKG, openpkg >= 20040130, make
PreReq:       OpenPKG, openpkg >= 20040130
AutoReq:      no
AutoReqProv:  no

%description
    These are the dos2unix, unix2dos, mac2unix and unix2mac text file
    format conversion utilities, originally found under SunOS/Solaris.

%track
    prog dos2unix:dos2unix = {
        version   = %{V_dos2unix}
        url       = http://www.xs4all.nl/~waterlan/dos2unix.html
        regex     = dos2unix-(__VER__)\.tar\.gz
    }
    prog dos2unix:unix2dos = {
        version   = %{V_unix2dos}
        url       = http://www.xs4all.nl/~waterlan/dos2unix.html
        regex     = unix2dos-(__VER__)\.tar\.gz
    }

%prep
    %setup -q -c
    %setup -q -T -D -a 1
    %patch -p0

%build
    ( cd dos2unix-%{V_dos2unix}
      %{l_make} %{l_mflags} \
          CC="%{l_cc} %{l_cflags -O}" \
          dos2unix
    ) || exit $?
    ( cd unix2dos-%{V_unix2dos}
      %{l_make} %{l_mflags} \
          CC="%{l_cc} %{l_cflags -O}" \
          unix2dos
    ) || exit $?

%install
    rm -rf $RPM_BUILD_ROOT
    %{l_shtool} mkdir -f -p -m 755 \
        $RPM_BUILD_ROOT%{l_prefix}/bin \
        $RPM_BUILD_ROOT%{l_prefix}/man/man1
    %{l_shtool} install -c -s -m 755 \
        dos2unix-*/dos2unix $RPM_BUILD_ROOT%{l_prefix}/bin/
    %{l_shtool} install -c -m 644 \
        dos2unix-*/dos2unix.1 $RPM_BUILD_ROOT%{l_prefix}/man/man1/
    %{l_shtool} install -c -s -m 755 \
        unix2dos-*/unix2dos $RPM_BUILD_ROOT%{l_prefix}/bin/
    %{l_shtool} install -c -m 644 \
        unix2dos-*/unix2dos.1 $RPM_BUILD_ROOT%{l_prefix}/man/man1/
    %{l_shtool} mkln \
        $RPM_BUILD_ROOT%{l_prefix}/bin/dos2unix \
        $RPM_BUILD_ROOT%{l_prefix}/bin/mac2unix
    %{l_shtool} mkln \
        $RPM_BUILD_ROOT%{l_prefix}/bin/unix2dos \
        $RPM_BUILD_ROOT%{l_prefix}/bin/unix2mac
    %{l_shtool} mkln \
        $RPM_BUILD_ROOT%{l_prefix}/man/man1/dos2unix.1 \
        $RPM_BUILD_ROOT%{l_prefix}/man/man1/mac2unix.1
    %{l_shtool} mkln \
        $RPM_BUILD_ROOT%{l_prefix}/man/man1/unix2dos.1 \
        $RPM_BUILD_ROOT%{l_prefix}/man/man1/unix2mac.1
    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT %{l_files_std}

%files -f files

%clean
    rm -rf $RPM_BUILD_ROOT

