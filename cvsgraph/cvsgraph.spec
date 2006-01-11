##
##  cvsgraph.spec -- OpenPKG RPM Package Specification
##  Copyright (c) 2000-2006 OpenPKG Foundation e.V. <http://openpkg.net/>
##  Copyright (c) 2000-2006 Ralf S. Engelschall <http://engelschall.com/>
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
Name:         cvsgraph
Summary:      CVS repository browser
URL:          http://www.akhphd.au.dk/~bertho/cvsgraph
Vendor:       Bertho Stultiens
Packager:     OpenPKG
Distribution: OpenPKG
Class:        EVAL
Group:        Development
License:      BSD
Version:      1.6.0
Release:      20060111

#   list of sources
Source0:      http://www.akhphd.au.dk/~bertho/cvsgraph/release/cvsgraph-%{version}.tar.gz

#   build information
Prefix:       %{l_prefix}
BuildRoot:    %{l_buildroot}
BuildPreReq:  OpenPKG, openpkg >= 2.5.0, gd, jpeg, png, freetype, zlib
PreReq:       OpenPKG, openpkg >= 2.5.0, gd, jpeg, png, freetype, zlib
AutoReq:      no
AutoReqProv:  no

%description
    CvsGraph is a utility to make a graphical representation of all revisions
    and branches of a file in a CVS/RCS repository. It has been inspired by
    the 'graph' option in WinCVS, but I could not find a stand-alone version
    of this graph code. So, it was time to write one.

%track
    prog cvsgraph = {
        version   = %{version}
        url       = http://www.akhphd.au.dk/~bertho/cvsgraph/release/
        regex     = cvsgraph-(__VER__)\.tar\.gz
    }

%prep
    %setup -q

%build
    #   configure
    ./configure \
        --prefix=%{l_prefix} \
        --sysconfdir=%{l_prefix}/etc/cvsgraph \
        --with-gd-inc=%{l_prefix}/include \
        --with-gd-lib=%{l_prefix}/lib
    #   build
    %{l_make} %{l_mflags -O}

%install
    rm -rf $RPM_BUILD_ROOT
    %{l_shtool} mkdir -f -p -m 755 \
        $RPM_BUILD_ROOT%{l_prefix}/bin \
        $RPM_BUILD_ROOT%{l_prefix}/etc/cvsgraph \
        $RPM_BUILD_ROOT%{l_prefix}/man/man1 \
        $RPM_BUILD_ROOT%{l_prefix}/man/man5
    %{l_shtool} install -c -m 755 \
        cvsgraph $RPM_BUILD_ROOT%{l_prefix}/bin/
    %{l_shtool} install -c -m 644 \
        cvsgraph.conf $RPM_BUILD_ROOT%{l_prefix}/etc/cvsgraph/
    %{l_shtool} install -c -m 644 \
        cvsgraph.1 $RPM_BUILD_ROOT%{l_prefix}/man/man1/
    %{l_shtool} install -c -m 644 \
        cvsgraph.conf.5 $RPM_BUILD_ROOT%{l_prefix}/man/man5/
    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT %{l_files_std} \
        '%config(noreplace) %{l_prefix}/etc/cvsgraph/cvsgraph.conf'

%files -f files

%clean
    rm -rf $RPM_BUILD_ROOT

