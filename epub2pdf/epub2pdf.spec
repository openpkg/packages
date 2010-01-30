##
##  epub2pdf.spec -- OpenPKG RPM Package Specification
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

#   package information
Name:         epub2pdf
Summary:      EPUB/XML to PDF Format Converter
URL:          http://epub2pdf.com/
Vendor:       Brendan C. LeFebvre
Packager:     OpenPKG Foundation e.V.
Distribution: OpenPKG Community
Class:        EVAL
Group:        Print
License:      GPL
Version:      0.2
Release:      20100130

#   list of sources
Source0:      http://epub2pdf.com/files/epub2pdf-%{version}.zip
Source1:      http://epub2pdf.com/files/epub2pdf-%{version}-src-all.zip
Source2:      epub2pdf.build.xml
Source3:      epub2pdf.sh

#   build information
Prefix:       %{l_prefix}
BuildRoot:    %{l_buildroot}
BuildPreReq:  OpenPKG, openpkg >= 20060823, java, JAVA-JDK, infozip, ant
PreReq:       OpenPKG, openpkg >= 20060823, java, JAVA-JDK
AutoReq:      no
AutoReqProv:  no

%description
    epub2pdf is a command-line tool that quickly generates PDF files
    from EPUB ebooks. It allows the user to specify page size, fonts,
    margins, and default paragraph alignment.

%track
    prog epub2pdf = {
        version   = %{version}
        url       = http://epub2pdf.com/
        regex     = epub2pdf-(__VER__)\.zip
    }

%prep
    %setup -q -T -c
    unzip -q -x %{SOURCE0} || exit $?
    unzip -q -x %{SOURCE1} || exit $?

%build
    mkdir src
    ( cd src && jar xf ../epub2pdf-*-src.jar ) || exit $?
    %{l_shtool} subst \
        -e 's;epub2pdf\.properties;%{l_prefix}/etc/epub2pdf/epub2pdf.properties;g' \
        src/com/amphisoft/epub2pdf/Converter.java
    %{l_shtool} subst \
        -e 's;etc/xhtml/catalog\.xml;%{l_prefix}/share/epub2pdf/xhtml/catalog.xml;g' \
        src/com/amphisoft/epub2pdf/content/XhtmlHandler.java
    %{l_shtool} subst \
        -e 's;lib/fonts;%{l_prefix}/share/epub2pdf/fonts;g' \
        src/com/amphisoft/epub2pdf/content/TextFactory.java
    mkdir obj
    cp %{SOURCE epub2pdf.build.xml} build.xml
    ant compile
    ant link

%install
    rm -rf $RPM_BUILD_ROOT
    %{l_shtool} mkdir -f -p -m 755 \
        $RPM_BUILD_ROOT%{l_prefix}/bin \
        $RPM_BUILD_ROOT%{l_prefix}/etc/epub2pdf \
        $RPM_BUILD_ROOT%{l_prefix}/lib/epub2pdf \
        $RPM_BUILD_ROOT%{l_prefix}/share/epub2pdf/xhtml \
        $RPM_BUILD_ROOT%{l_prefix}/share/epub2pdf/fonts
    %{l_shtool} install -c -m 755 %{l_value -s -a} \
        %{SOURCE epub2pdf.sh} \
        $RPM_BUILD_ROOT%{l_prefix}/bin/epub2pdf
    %{l_shtool} install -c -m 644 \
        epub2pdf/epub2pdf.jar epub2pdf/lib/*.jar \
        $RPM_BUILD_ROOT%{l_prefix}/lib/epub2pdf/
    %{l_shtool} install -c -m 644 \
        epub2pdf/epub2pdf.properties \
        $RPM_BUILD_ROOT%{l_prefix}/etc/epub2pdf/
    cp epub2pdf/etc/xhtml/* \
        $RPM_BUILD_ROOT%{l_prefix}/share/epub2pdf/xhtml/
    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT \
        %{l_files_std} \
        '%config %{l_prefix}/etc/epub2pdf/*'

%files -f files

%clean
    rm -rf $RPM_BUILD_ROOT

