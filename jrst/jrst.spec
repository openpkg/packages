##
##  jrst.spec -- OpenPKG RPM Package Specification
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
Name:         jrst
Summary:      Java reStructuredText Formatter
URL:          http://jrst.labs.libre-entreprise.org/jrst/en/
Vendor:       Code Lutin
Packager:     OpenPKG Foundation e.V.
Distribution: OpenPKG Community
Class:        EVAL
Group:        Typesetting
License:      LGPL
Version:      0.8.4
Release:      20090223

#   list of sources
Source0:      http://labs.libre-entreprise.org/frs/download.php/724/jrst-%{version}.zip
Source1:      jrst.sh

#   build information
Prefix:       %{l_prefix}
BuildRoot:    %{l_buildroot}
BuildPreReq:  OpenPKG, openpkg >= 20060823, infozip
PreReq:       OpenPKG, openpkg >= 20060823, java, JAVA-JDK
AutoReq:      no
AutoReqProv:  no

%description
    reStructuredText format is a document description format. Like other
    LaTex or DocBook it can be converted toward a multitude of formats.
    These formats have usually invading syntax which, if it is necessary
    for very specific documents, becomes useless when it is used to
    quickly creating a simple document. RST has a so simple syntax that
    it becomes almost invisible. JRST is a Java ReStructuredText parser
    enabling to create a tree representation document. It becomes easy
    to generate document representation towards differents fomats.

%track
    prog jrst = {
        version   = %{version}
        url       = http://labs.libre-entreprise.org/frs/?group_id=54
        regex     = jrst-(__VER__)\.zip
    }

%prep
    %setup -q -T -c
    cd ..
    unzip -q -x %{SOURCE0}

%build

%install
    rm -rf $RPM_BUILD_ROOT
    %{l_shtool} mkdir -f -p -m 755 \
        $RPM_BUILD_ROOT%{l_prefix}/bin \
        $RPM_BUILD_ROOT%{l_prefix}/libexec/jrst \
        $RPM_BUILD_ROOT%{l_prefix}/lib/jrst
    %{l_shtool} install -c -m 644 \
        *.jar $RPM_BUILD_ROOT%{l_prefix}/libexec/jrst/
    %{l_shtool} install -c -m 644 \
        lib/* $RPM_BUILD_ROOT%{l_prefix}/lib/jrst/
    %{l_shtool} install -c -m 755 %{l_value -s -a} \
        %{SOURCE jrst.sh} $RPM_BUILD_ROOT%{l_prefix}/bin/jrst
    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT %{l_files_std}

%files -f files

%clean
    rm -rf $RPM_BUILD_ROOT

