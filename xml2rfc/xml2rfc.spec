##
##  xml2rfc.spec -- OpenPKG RPM Specification
##  Copyright (c) 2000-2004 The OpenPKG Project <http://www.openpkg.org/>
##  Copyright (c) 2000-2004 Ralf S. Engelschall <rse@engelschall.com>
##  Copyright (c) 2000-2004 Cable & Wireless <http://www.cw.com/>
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
Name:         xml2rfc
Summary:      RFC XML Source to RFC NROFF/HTML Output Rendering
URL:          http://xml.resource.org/
Vendor:       Marshall T. Rose
Packager:     The OpenPKG Project
Distribution: OpenPKG
Class:        EVAL
Group:        SGML
License:      Open Source
Version:      1.23
Release:      20040410

#   list of sources
Source0:      http://xml.resource.org/authoring/xml2rfc-%{version}.tgz
Source1:      http://xml.resource.org/public/rfc/bibxml.tgz
Source2:      http://xml.resource.org/public/rfc/bibxml2.tgz
Source3:      http://xml.resource.org/public/rfc/bibxml3.tgz
Source4:      http://xml.resource.org/public/rfc/bibxml4.tgz
Source5:      http://xml.resource.org/public/rfc/bibxml5.tgz

#   build information
Prefix:       %{l_prefix}
BuildRoot:    %{l_buildroot}
BuildPreReq:  OpenPKG, openpkg >= 20030103
PreReq:       OpenPKG, openpkg >= 20030103, tcl
AutoReq:      no
AutoReqProv:  no

%description
    A handy little tool, xml2rfc, will allow you to take your XML
    source (using the format defined in RFC 2629) and see how the
    results look like in the original ASCII look-and-feel or the new
    modern HTML rendition of that look-and-feel.

%track
    prog xml2rfc = {
        version   = %{version}
        url       = http://xml.resource.org/authoring/
        regex     = xml2rfc-(\d+\.\d+)\.tgz
    }

%prep
    %setup -q

%build
    sed <xml2rfc.tcl >xml2rfc \
        -e 's;exec wish;exec %{l_prefix}/bin/tclsh;g' \
        -e 's;exec tclsh;exec %{l_prefix}/bin/tclsh;g' \
        -e '7s;^.*;set env(XML_LIBRARY) {%{l_prefix}/share/xml2rfc/reference};'

%install
    rm -rf $RPM_BUILD_ROOT
    %{l_shtool} mkdir -f -p -m 755 \
        $RPM_BUILD_ROOT%{l_prefix}/bin \
        $RPM_BUILD_ROOT%{l_prefix}/share/xml2rfc/reference
    %{l_shtool} install -c -m 755 \
        xml2rfc $RPM_BUILD_ROOT%{l_prefix}/bin/xml2rfc
    %{l_shtool} install -c -m 644 \
        rfc2629.* draft-mrose-writing-rfcs.* \
        $RPM_BUILD_ROOT%{l_prefix}/share/xml2rfc/
    ( cd $RPM_BUILD_ROOT%{l_prefix}/share/xml2rfc/reference/
      %{l_gzip} -d <%{SOURCE1} | %{l_tar} xf -
      %{l_gzip} -d <%{SOURCE2} | %{l_tar} xf -
      %{l_gzip} -d <%{SOURCE3} | %{l_tar} xf -
      %{l_gzip} -d <%{SOURCE4} | %{l_tar} xf -
      %{l_gzip} -d <%{SOURCE5} | %{l_tar} xf -
      rm -f .htaccess browse.html index.xml
    ) || exit $?
    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT %{l_files_std}

%files -f files

%clean
    rm -rf $RPM_BUILD_ROOT

