##
##  latex2html.spec -- OpenPKG RPM Specification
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
%define       V_dist   2002-2-1
%define       V_opkg   2002.2.1

#   package information
Name:         latex2html
Summary:      LaTeX to HTML Conversion
URL:          http://www.latex2html.org/
Vendor:       Nikos Drakos
Packager:     The OpenPKG Project
Distribution: OpenPKG
Class:        PLUS
Group:        Converter
License:      GPL
Version:      %{V_opkg}
Release:      20040207

#   list of sources
Source0:      http://saftsack.fs.uni-bayreuth.de/~latex2ht/current/latex2html-%{V_dist}.tar.gz
Patch0:       latex2html.patch

#   build information
Prefix:       %{l_prefix}
BuildRoot:    %{l_buildroot}
BuildPreReq:  OpenPKG, openpkg >= 20040130, perl, ghostscript, tetex, png, netpbm
PreReq:       OpenPKG, openpkg >= 20040130, perl, ghostscript, tetex, png, netpbm
AutoReq:      no
AutoReqProv:  no

%description
    LaTeX2HTML is a full-featured conversion utility which transforms
    LaTeX print documents into HTML online documents.

%track
    prog latex2html = {
        version   = %{V_dist}
        url       = http://saftsack.fs.uni-bayreuth.de/~latex2ht/current/
        regex     = latex2html-(__VER__)\.tar\.gz
    }

%prep
    %setup -q -n latex2html-%{V_dist}
    %patch -p0

%build
    CC="%{l_cc}" \
    CXX="%{l_cxx}" \
    CFLAGS="%{l_cflags -O}" \
    CXXFLAGS="%{l_cxxflags -O}" \
    CPPFLAGS="%{l_cppflags}" \
    LDFLAGS="%{l_ldflags}" \
    ./configure \
        --prefix=%{l_prefix} \
        --libdir=%{l_prefix}/share/latex2html \
        --shlibdir=%{l_prefix}/share/latex2html \
        --with-iconpath=/latex2html \
        --with-iconstorage=%{l_prefix}/pub/latex2html \
        --with-perl=%{l_prefix}/bin/perl \
        --with-mktexlsr=true \
        --enable-images \
        --enable-eps \
        --enable-gif \
        --enable-png \
        --enable-pipes \
        --enable-paths \
        --enable-wrapper
    %{l_make} %{l_mflags -O}

%install
    rm -rf $RPM_BUILD_ROOT
    %{l_shtool} mkdir -f -p -m 755 \
        $RPM_BUILD_ROOT%{l_prefix}/bin \
        $RPM_BUILD_ROOT%{l_prefix}/share/latex2html
    export DESTDIR=$RPM_BUILD_ROOT
    %{l_make} %{l_mflags} install DESTDIR="$DESTDIR"
    rm -rf $RPM_BUILD_ROOT%{l_prefix}/share/latex2html/docs
    rm -rf $RPM_BUILD_ROOT%{l_prefix}/pub/latex2html
    ln -s ../share/latex2html/icons $RPM_BUILD_ROOT%{l_prefix}/pub/latex2html
    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT \
        %{l_files_std} \
        '%not %dir %{l_prefix}/share/texmf/tex/latex' \
        '%not %dir %{l_prefix}/share/texmf/tex' \
        '%not %dir %{l_prefix}/share/texmf'

%files -f files

%clean
    rm -rf $RPM_BUILD_ROOT

%post
    echo "Running mktexlsr to rebuild teTeX ls-R database..." | %{l_rpmtool} msg -t notice
    $RPM_INSTALL_PREFIX/bin/mktexlsr

%preun
    if [ $1 -eq 0 ]; then
        rm -f $RPM_INSTALL_PREFIX/share/texmf/ls-R >/dev/null 2>&1 || true
    fi

