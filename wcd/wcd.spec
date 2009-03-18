##
##  wcd.spec -- OpenPKG RPM Package Specification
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
Name:         wcd
Summary:      Wherever Change Directory
URL:          http://www.xs4all.nl/~waterlan/
Vendor:       Erwin Waterlander
Packager:     OpenPKG Foundation e.V.
Distribution: OpenPKG Community
Class:        EVAL
Group:        Terminal
License:      GPL
Version:      4.1.0
Release:      20090318

#   list of sources
Source0:      http://www.xs4all.nl/~waterlan/wcd-%{version}-src.tar.gz
Patch0:       wcd.patch

#   build information
Prefix:       %{l_prefix}
BuildRoot:    %{l_buildroot}
BuildPreReq:  OpenPKG, openpkg >= 20060823, gcc, make
PreReq:       OpenPKG, openpkg >= 20060823
BuildPreReq:  ncurses
PreReq:       ncurses
AutoReq:      no
AutoReqProv:  no

%description
    WCD is another Norton Change Directory (NCD) clone for Unix -- with
    more features. WCD is a program to change directory fast. It saves
    time typing at the keyboard. One needs to type only a part of a
    directory name and WCD will jump to it. By default WCD searches for
    a directory with a name that begins with what has been typed, but
    the use of wildcards is also fully supported.

%track
    prog wcd = {
        version   = %{version}
        url       = http://www.xs4all.nl/~waterlan/
        regex     = wcd-(\d+\.\d+\.\d+)-src\.tar\.gz
    }

%prep
    %setup -q
    %patch -p0

%build
    cd src
    %{l_make} %{l_mflags -O} \
        -f Makefile.ncurses.gcc \
        CC="%{l_cc}" \
        NCFLAG="%{l_cppflags ncurses .}" \
        NLFLAG="%{l_ldflags}"

%install
    rm -rf $RPM_BUILD_ROOT
    %{l_shtool} mkdir -f -p -m 755 \
        $RPM_BUILD_ROOT%{l_prefix}/bin \
        $RPM_BUILD_ROOT%{l_prefix}/man/cat1
    %{l_shtool} install -c -s -m 755 \
        src/wcd.exe $RPM_BUILD_ROOT%{l_prefix}/bin/wcd
    %{l_shtool} install -c -m 644 \
        doc/wcd.txt $RPM_BUILD_ROOT%{l_prefix}/man/cat1/wcd.1
    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT %{l_files_std}

%files -f files

%clean
    rm -rf $RPM_BUILD_ROOT

