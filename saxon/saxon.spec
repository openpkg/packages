##
##  saxon.spec -- OpenPKG RPM Specification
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

#   package versions
%define       V_here 6.5.3
%define       V_real 6_5_3

#   package information
Name:         saxon
Summary:      XSLT Processor
URL:          http://saxon.sourceforge.net/
Vendor:       Michael H. Kay
Packager:     The OpenPKG Project
Distribution: OpenPKG
Class:        EVAL
Group:        Text
License:      MPL
Version:      %{V_here}
Release:      20040207

#   list of sources
Source0:      http://osdn.dl.sourceforge.net/sourceforge/saxon/saxon%{V_real}.zip
Source1:      saxon.sh

#   build information
Prefix:       %{l_prefix}
BuildRoot:    %{l_buildroot}
BuildPreReq:  OpenPKG, openpkg >= 20040130, infozip
PreReq:       OpenPKG, openpkg >= 20040130, JRE
AutoReq:      no
AutoReqProv:  no

%description
    Saxon is an XSLT processor which implements the Version 1.0 XSLT and
    XPath Recommendations from the World Wide Web Consortium. with a
    number of powerful extensions. This version of Saxon also includes
    many of the new features defined in the XSLT 1.1 working draft.

%track
    prog saxon = {
        version   = %{V_real}
        url       = http://prdownloads.sourceforge.net/saxon/
        regex     = saxon(6[\d_]+)\.zip
    }

%prep
    %setup -T -c
    %{l_prefix}/bin/unzip -x %{SOURCE0}

%build
    #   noop

%install
    rm -rf $RPM_BUILD_ROOT
    %{l_shtool} mkdir -f -p -m 755 \
        $RPM_BUILD_ROOT%{l_prefix}/bin \
        $RPM_BUILD_ROOT%{l_prefix}/libexec/saxon
    %{l_shtool} install -c -m 755 %{l_value -s -a} \
        %{SOURCE saxon.sh} $RPM_BUILD_ROOT%{l_prefix}/bin/saxon
    %{l_shtool} install -c -m 644 \
        saxon.jar $RPM_BUILD_ROOT%{l_prefix}/libexec/saxon/
    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT %{l_files_std}

%files -f files

%clean
    rm -rf $RPM_BUILD_ROOT

