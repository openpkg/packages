##
##  httrack.spec -- OpenPKG RPM Package Specification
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

#   package versions
%define       V_major    3
%define       V_minor    43
%define       V_revision 9

#   package information
Name:         httrack
Summary:      Offline Browser Utility
URL:          http://www.httrack.com/
Vendor:       Xavier Roche
Packager:     OpenPKG Foundation e.V.
Distribution: OpenPKG Community
Class:        EVAL
Group:        Web
License:      GPL
Version:      %{V_major}.%{V_minor}.%{V_revision}
Release:      20100105

#   list of sources
Source0:      http://www.httrack.com/httrack-%{V_major}.%{V_minor}-%{V_revision}.tar.gz
Source1:      httrack.conf
Patch0:       httrack.patch

#   build information
Prefix:       %{l_prefix}
BuildRoot:    %{l_buildroot}
BuildPreReq:  OpenPKG, openpkg >= 20040130
PreReq:       OpenPKG, openpkg >= 20040130
BuildPreReq:  zlib
PreReq:       zlib
AutoReq:      no
AutoReqProv:  no

%description
    HTTrack is a free and easy to use offline browser utility. It allows
    you to download a World Wide Web site from the Internet to a local
    directory, building recursively all directories, getting HTML,
    images, and other files from the server to your computer. HTTrack
    arranges the original site's relative link structure. Simply open a
    page of the "mirrored" website in your browser, and you can browse
    the site from link to link, as if you were viewing it online.
    HTTrack can also update an existing mirrored site, and resume
    interrupted downloads. HTTrack is fully configurable, and has an
    integrated help system.

%track
    prog httrack = {
        version = %{V_major}.%{V_minor}-%{V_revision}
        url     = http://www.httrack.com/page/2/en/index.html
        regex   = httrack-(__VER__)\.tar\.gz
    }

%prep
    %setup -q -n httrack-%{V_major}.%{V_minor}.%{V_revision}
    %patch -p0

%build
    CC="%{l_cc}" \
    CFLAGS="%{l_cflags -O}" \
    CPPFLAGS='%{l_cppflags} -DHTS_ETCPATH=\"%{l_prefix}/etc/httrack\"' \
    LDFLAGS="%{l_ldflags}" \
    ./configure \
        --prefix=%{l_prefix} \
        --mandir=%{l_prefix}/man \
        --sysconfdir=%{l_prefix}/etc/httrack \
        --disable-shared
    %{l_make} %{l_mflags}

%install
    rm -rf $RPM_BUILD_ROOT
    %{l_shtool} mkdir -f -p -m 755 \
        $RPM_BUILD_ROOT%{l_prefix}/etc/httrack
    %{l_make} %{l_mflags} install DESTDIR=$RPM_BUILD_ROOT
    %{l_shtool} install -c -m 644 \
        %{SOURCE httrack.conf} $RPM_BUILD_ROOT%{l_prefix}/etc/httrack/
    rm -rf $RPM_BUILD_ROOT%{l_prefix}/share/doc
    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT \
        %{l_files_std} \
        '%config %{l_prefix}/etc/httrack/*'

%files -f files

%clean
    rm -rf $RPM_BUILD_ROOT

