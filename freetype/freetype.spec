##
##  freetype.spec -- OpenPKG RPM Package Specification
##  Copyright (c) 2000-2005 OpenPKG Foundation e.V. <http://openpkg.net/>
##  Copyright (c) 2000-2005 Ralf S. Engelschall <http://engelschall.com/>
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
Name:         freetype
Summary:      TrueType Font (TTF) Rendering Library
URL:          http://www.freetype.org/
Vendor:       Free Software Foundation
Packager:     OpenPKG
Distribution: OpenPKG
Class:        BASE
Group:        Graphics
License:      GPL
Version:      2.1.9
Release:      20050630

#   package options
%option       with_shared   no

#   list of sources
Source0:      ftp://ftp.freetype.org/freetype/freetype2/freetype-%{version}.tar.gz
Patch0:       freetype.patch

#   build information
Prefix:       %{l_prefix}
BuildRoot:    %{l_buildroot}
BuildPreReq:  OpenPKG, openpkg >= 20040130, make, grep
PreReq:       OpenPKG, openpkg >= 20040130
AutoReq:      no
AutoReqProv:  no

%description
    FreeType is a software font engine that is designed to be small,
    efficient, highly customizable and portable while capable of
    producing high-quality output (glyph images). It can be used in
    graphics libraries, display servers, font conversion tools, text
    image generation tools, and many other products as well. FreeType
    is a font service and doesn't provide APIs to perform higher-level
    features, like text layout or graphics processing (e.g. colored text
    rendering, "hollowing", etc..). However, it greatly simplifies these
    tasks by providing a simple, easy to use and uniform interface to
    access the content of font files.

%track
    prog freetype = {
        version   = %{version}
        url       = ftp://ftp.freetype.org/freetype/freetype2/
        regex     = freetype-(\d+\.\d+(\.\d+)?)\.tar\.gz
    }

%prep
    %setup -q
    %patch -p0
    %{l_shtool} subst \
        -e '/LINENO: error: C[+]* preprocessor/{N;N;N;N;s/.*/:/;}' \
        builds/unix/configure

%build
%if "%{with_shared}" == "yes"
    %{l_make} %{l_mflags} setup \
        CFG="--prefix=%{l_prefix} --enable-shared --disable-static"
    %{l_make} %{l_mflags} install DESTDIR=$RPM_BUILD_ROOT
    mv $RPM_BUILD_ROOT%{l_prefix}/lib dyn
    rm -rf $RPM_BUILD_ROOT
%endif
    %{l_make} %{l_mflags} setup \
        CFG="--prefix=%{l_prefix} --disable-shared"
    %{l_make} %{l_mflags}

%install
    rm -rf $RPM_BUILD_ROOT
    %{l_make} %{l_mflags} install DESTDIR=$RPM_BUILD_ROOT
%if "%{with_shared}" == "yes"
    %{l_shtool} mkdir -f -p -m 755 \
        $RPM_BUILD_ROOT%{l_prefix}/lib/ftdyn
    %{l_shtool} install -c -m 644 \
        dyn/lib*.s[ol]* dyn/pkgconfig/*.pc $RPM_BUILD_ROOT%{l_prefix}/lib/ftdyn/
%endif
    rm -f $RPM_BUILD_ROOT%{l_prefix}/bin/*.orig
    strip $RPM_BUILD_ROOT%{l_prefix}/bin/* >/dev/null 2>&1 || true
    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT \
        %{l_files_std} \
        '%not %dir %{l_prefix}/lib/pkgconfig' \
        '%not %dir %{l_prefix}/share/aclocal'

%files -f files

%clean
    rm -rf $RPM_BUILD_ROOT

