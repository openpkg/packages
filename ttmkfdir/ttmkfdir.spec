##
##  ttmkfdir.spec -- OpenPKG RPM Specification
##  Copyright (c) 2000-2005 The OpenPKG Project <http://www.openpkg.org/>
##  Copyright (c) 2000-2005 Ralf S. Engelschall <rse@engelschall.com>
##  Copyright (c) 2000-2005 Cable & Wireless <http://www.cw.com/>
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
Name:         ttmkfdir
Summary:      TrueType Font Directory Utility
URL:          http://www.joerg-pommnitz.de/TrueType/xfsft.html
Vendor:       Jörg Pommnitz
Packager:     The OpenPKG Project
Distribution: OpenPKG
Class:        PLUS
Group:        Graphics
License:      GPL
Version:      20021109
Release:      20040207

#   list of sources
Source0:      http://people.redhat.com/yshao/ttmkfdir2.%{version}.tar.bz2
Patch0:       ttmkfdir.patch

#   build information
Prefix:       %{l_prefix}
BuildRoot:    %{l_buildroot}
BuildPreReq:  OpenPKG, openpkg >= 20040130, gcc, make, flex
PreReq:       OpenPKG, openpkg >= 20040130
BuildPreReq:  freetype, zlib, getopt
PreReq:       freetype, zlib, getopt
AutoReq:      no
AutoReqProv:  no

%description
    ttmkfdir is a small Freetype based utility which performs the same
    job as the standard X11 mkfontdir utility, but for TrueType fonts
    (TTF): it generates the fonts.scale/fonts.dir files which are
    necessary for the X11 server to know about fonts in a directory.

%track
    prog ttmkfdir = {
        version   = %{version}
        url       = http://people.redhat.com/yshao/
        regex     = ttmkfdir2\.(__VER__)\.tar\.bz2
    }

%prep
    %setup -q -n ttmkfdir2
    %patch -p0

%build
    %{l_make} %{l_mflags} \
        FREETYPE_INCDIR=%{l_prefix}/include \
        FREETYPE_LIBDIR=%{l_prefix}/lib

%install
    rm -rf $RPM_BUILD_ROOT
    %{l_shtool} mkdir -f -p -m 755 \
        $RPM_BUILD_ROOT%{l_prefix}/bin
    %{l_shtool} install -c -s -m 755 \
        ttmkfdir $RPM_BUILD_ROOT%{l_prefix}/bin/
    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT %{l_files_std}

%files -f files

%clean
    rm -rf $RPM_BUILD_ROOT

