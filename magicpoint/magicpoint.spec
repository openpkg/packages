##
##  magicpoint.spec -- OpenPKG RPM Package Specification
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
Name:         magicpoint
Summary:      Slideset Presentation Tool
URL:          http://member.wide.ad.jp/wg/mgp/
Vendor:       WIDE Project
Packager:     OpenPKG Foundation e.V.
Distribution: OpenPKG Community
Class:        EVAL
Group:        Graphics
License:      GPL
Version:      20081229
Release:      20081229

#   list of sources
Source0:      ftp://sh.wide.ad.jp/WIDE/free-ware/mgp-snap/mgp-snap-%{version}.tar.gz
Source1:      ftp://sh.wide.ad.jp/WIDE/free-ware/mgp/ttf.tar.gz
Source2:      default.mgp
Patch0:       magicpoint.patch

#   build information
Prefix:       %{l_prefix}
BuildRoot:    %{l_buildroot}
BuildPreReq:  OpenPKG, openpkg >= 20040130, flex, bison, make, gcc
PreReq:       OpenPKG, openpkg >= 20040130, perl
BuildPreReq:  X11, zlib, giflib, png, xft, fontconfig
PreReq:       X11, zlib, giflib, png, xft, fontconfig
AutoReq:      no
AutoReqProv:  no

%description
    Magicpoint is an X11-based presentation tool which renders
    slides from a markup language based description.

%track
    prog magicpoint = {
        version   = %{version}
        url       = ftp://sh.wide.ad.jp/WIDE/free-ware/mgp-snap/
        regex     = mgp-snap-(__VER__)\.tar\.gz
    }

%prep
    %setup -q -n kit
    %setup -q -n kit -T -D -a 1
    %patch -p0

%build
    #   patch paths to data directory
    %{l_shtool} subst \
        -e 's;/usr/X11R6/lib/X11/mgp;%{l_prefix}/share/mgp;g' \
        USAGE
    %{l_shtool} subst \
        -e 's;\$(LIBDIR)/mgp;%{l_prefix}/share/mgp;g' \
        -e '/^SYS_LIBRARIES=/s;$; -lz;g' \
        Imakefile.in
    %{l_shtool} subst \
        -e 's;/usr/include/gif_lib.h;%{l_prefix}/include/gif_lib.h;g' \
        configure
    ( echo 'ac_cv_path_mgp_cv_path_perl="%{l_prefix}/bin/perl"'
    ) >config.cache
    CC="%{l_cc}" \
    CFLAGS="%{l_cflags -O}" \
    CPPFLAGS="%{l_cppflags}" \
    LDFLAGS="%{l_ldflags}" \
    ./configure \
        --cache-file=./config.cache \
        --prefix=%{l_prefix} \
        --disable-imlib \
        --disable-vflib \
        --disable-nls \
        --enable-xft2 \
        --with-x \
        --x-includes=`%{l_rc} --query x11_incdir` \
        --x-libraries=`%{l_rc} --query x11_libdir`
    PATH="`%{l_rc} --query x11_bindir`:$PATH"
    x11config=`%{l_rc} --query x11_libdir`/X11/config
    imake -DHasGcc2 -UHasSunC -DUseInstalled -I$x11config
    %{l_make} Makefiles IMAKE_DEFINES="-DHasGcc2 -UHasSunC" MAKE=%{l_make}
    %{l_make} includes MAKE=%{l_make}
    %{l_make} %{l_mflags} MAKE=%{l_make}

%install
    rm -rf $RPM_BUILD_ROOT
    %{l_shtool} mkdir -f -p -m 755 \
        $RPM_BUILD_ROOT%{l_prefix}/bin \
        $RPM_BUILD_ROOT%{l_prefix}/man/man1 \
        $RPM_BUILD_ROOT%{l_prefix}/share/mgp/fonts \
        $RPM_BUILD_ROOT%{l_prefix}/share/mgp/image
    %{l_shtool} install -c -s -m 755 \
        mgp $RPM_BUILD_ROOT%{l_prefix}/bin/
    %{l_shtool} install -c -s -m 755 \
        mgp2ps $RPM_BUILD_ROOT%{l_prefix}/bin/
    %{l_shtool} install -c -m 755 \
        mgpembed.pl $RPM_BUILD_ROOT%{l_prefix}/bin/mgpembed
    %{l_shtool} install -c -m 755 \
        contrib/mgpnet $RPM_BUILD_ROOT%{l_prefix}/bin/
    %{l_shtool} install -c -s -m 755 \
        contrib/xwintoppm/xwintoppm $RPM_BUILD_ROOT%{l_prefix}/bin/
    %{l_shtool} install -c -m 644 \
        %{SOURCE default.mgp} $RPM_BUILD_ROOT%{l_prefix}/share/mgp/
    %{l_shtool} install -c -m 644 \
        sample/mgp[1-3].jpg $RPM_BUILD_ROOT%{l_prefix}/share/mgp/image/
    %{l_shtool} install -c -m 644 \
        ttf/typewriter.ttf ttf/standard.ttf ttf/thick.ttf \
        $RPM_BUILD_ROOT%{l_prefix}/share/mgp/fonts/
    %{l_shtool} install -c -m 644 \
        USAGE SYNTAX $RPM_BUILD_ROOT%{l_prefix}/share/mgp/
    %{l_shtool} install -c -m 644 \
        mgp.man $RPM_BUILD_ROOT%{l_prefix}/man/man1/mgp.1
    %{l_shtool} install -c -m 644 \
        mgp2ps.man $RPM_BUILD_ROOT%{l_prefix}/man/man1/mgp2ps.1
    %{l_shtool} install -c -m 644 \
        mgpembed.man $RPM_BUILD_ROOT%{l_prefix}/man/man1/mgpembed.1
    %{l_shtool} install -c -m 644 \
        contrib/mgpnet.man $RPM_BUILD_ROOT%{l_prefix}/man/man1/mgpnet.1
    %{l_shtool} install -c -m 644 \
        contrib/xwintoppm/xwintoppm.man $RPM_BUILD_ROOT%{l_prefix}/man/man1/xwintoppm.1
    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT %{l_files_std}

%files -f files

%clean
    rm -rf $RPM_BUILD_ROOT

