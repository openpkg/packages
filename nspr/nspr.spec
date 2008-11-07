##
##  nspr.spec -- OpenPKG RPM Package Specification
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
Name:         nspr
Summary:      Netscape Portable Runtime
URL:          http://www.mozilla.org/projects/nspr/
Vendor:       Mozilla
Packager:     OpenPKG Foundation e.V.
Distribution: OpenPKG Community
Class:        EVAL
Group:        Libraries
License:      MPL
Version:      4.7.3
Release:      20081107

#   list of sources
Source0:      ftp://ftp.mozilla.org/pub/mozilla.org/nspr/releases/v%{version}/src/nspr-%{version}.tar.gz
Source1:      nspr.pc
Patch0:       nspr.patch

#   build information
Prefix:       %{l_prefix}
BuildRoot:    %{l_buildroot}
BuildPreReq:  OpenPKG, openpkg >= 20040130, make, gcc
PreReq:       OpenPKG, openpkg >= 20040130
AutoReq:      no
AutoReqProv:  no

%description
    NSPR provides platform independence for non-GUI operating
    system facilities. These facilities include threads, thread
    synchronization, normal file and network I/O, interval timing and
    calendar time, basic memory management (malloc and free) and shared
    library linking.

%track
    prog nspr = {
        version   = %{version}
        url       = ftp://ftp.mozilla.org/pub/mozilla.org/nspr/releases/
        regex     = v(__VER__)
        url       = ftp://ftp.mozilla.org/pub/mozilla.org/nspr/releases/v__NEWVER__/src/
        regex     = nspr-(__VER__)\.tar\.gz
    }

%prep
    %setup -q
    %patch -p0

%build
    cd mozilla/nsprpub
    CC="%{l_cc}" \
    CFLAGS="%{l_cflags -O}" \
    ./configure \
        --prefix=%{l_prefix} \
        --with-pthreads \
        --disable-debug
    %{l_make} %{l_mflags -O}

%install
    rm -rf $RPM_BUILD_ROOT
    %{l_shtool} mkdir -f -p -m 755 \
        $RPM_BUILD_ROOT%{l_prefix}/include/nspr/obsolete \
        $RPM_BUILD_ROOT%{l_prefix}/include/nspr/private \
        $RPM_BUILD_ROOT%{l_prefix}/lib/nspr \
        $RPM_BUILD_ROOT%{l_prefix}/lib/pkgconfig
    %{l_shtool} install -c -m 644 \
        mozilla/nsprpub/dist/include/nspr/*.h \
        $RPM_BUILD_ROOT%{l_prefix}/include/nspr/
    %{l_shtool} install -c -m 644 \
        mozilla/nsprpub/dist/include/nspr/obsolete/*.h \
        $RPM_BUILD_ROOT%{l_prefix}/include/nspr/obsolete/
    %{l_shtool} install -c -m 644 \
        mozilla/nsprpub/dist/include/nspr/private/*.h \
        $RPM_BUILD_ROOT%{l_prefix}/include/nspr/private/
    %{l_shtool} install -c -m 644 \
        mozilla/nsprpub/dist/lib/*.a \
        $RPM_BUILD_ROOT%{l_prefix}/lib/nspr/
    %{l_shtool} install -c -m 755 %{l_value -s -a} \
        -e 's;@version@;%{version};g' \
        %{SOURCE nspr.pc} \
        $RPM_BUILD_ROOT%{l_prefix}/lib/pkgconfig/
    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT %{l_files_std}

%files -f files

%clean
    rm -rf $RPM_BUILD_ROOT

