##
##  star.spec -- OpenPKG RPM Specification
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

#   package version
%define       V_major  1.5
%define       V_minor  a58

#   package information
Name:         star
Summary:      Fast Tape Archiver (TAR)
URL:          http://www.fokus.gmd.de/research/cc/glone/employees/joerg.schilling/private/star.html
Vendor:       Jörg Schilling
Packager:     The OpenPKG Project
Distribution: OpenPKG
Class:        EVAL
Group:        Archiver
License:      GPL
Version:      %{V_major}%{V_minor}
Release:      20050224

#   list of sources
Source0:      ftp://ftp.berlios.de/pub/star/alpha/star-%{version}.tar.bz2
Patch0:       star.patch

#   build information
Prefix:       %{l_prefix}
BuildRoot:    %{l_buildroot}
BuildPreReq:  OpenPKG, openpkg >= 20040130, make
PreReq:       OpenPKG, openpkg >= 20040130
AutoReq:      no
AutoReqProv:  no

%description
    Star is a very fast, POSIX-compliant Tar archiver. It reads and
    writes POSIX compliant Tar archives as well as non-POSIX GNU
    Tar archives. Star is the first free POSIX.1-2001 compliant Tar
    implementation. It saves many files together into a single tape or
    disk archive, and can restore individual files from the archive. It
    includes a FIFO for speed, a pattern matcher, multi-volume support,
    the ability to archive sparse files and ACLs, the ability to archive
    extended file flags, automatic archive format detection, automatic
    byte order recognition, automatic archive compression/decompression,
    remote archives, and special features that allow star to be used for
    full and incremental backups.

%track
    prog star = {
        version   = %{version}
        url       = ftp://ftp.berlios.de/pub/star/alpha/
        regex     = star-(\d+\.\d+(\.\d+)*([ab]\d+)?)\.tar\.bz2
    }

%prep
    %setup -q -n star-%{V_major}
    %patch -p0

%build
    %{l_make} %{l_mflags -O} \
        CC="%{l_cc}" \
        CFLAGS="%{l_cflags}"

%install
    rm -rf $RPM_BUILD_ROOT
    %{l_shtool} mkdir -f -p -m 755 \
        $RPM_BUILD_ROOT%{l_prefix}/bin \
        $RPM_BUILD_ROOT%{l_prefix}/man/man1
    %{l_shtool} install -c -s -m 755 \
        star/OBJ/*/star_fat \
        $RPM_BUILD_ROOT%{l_prefix}/bin/star
    %{l_shtool} install -c -s -m 755 \
        rmt/OBJ/*/rmt \
        $RPM_BUILD_ROOT%{l_prefix}/bin/
    %{l_shtool} install -c -m 644 \
        star/star.1 rmt/rmt.1 \
        $RPM_BUILD_ROOT%{l_prefix}/man/man1/
    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT %{l_files_std}

%files -f files

%clean
    rm -rf $RPM_BUILD_ROOT

