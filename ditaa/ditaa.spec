##
##  ditaa.spec -- OpenPKG RPM Specification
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

#   package version
%define       V_dist 0_6b
%define       V_opkg 0.6b

#   package information
Name:         ditaa
Summary:      Diagrams Through ASCII Art
URL:          http://ditaa.sourceforge.net/
Vendor:       Stathis Sideris
Packager:     The OpenPKG Project
Distribution: OpenPKG
Class:        EVAL
Group:        Graphics
License:      GPL
Version:      %{V_opkg}
Release:      20040929

#   list of sources
Source0:      http://osdn.dl.sourceforge.net/sourceforge/ditaa/ditaa%{V_dist}.jar
Source1:      http://osdn.dl.sourceforge.net/sourceforge/ditaa/ditaa%{V_dist}_manual.tar.gz

#   build information
Prefix:       %{l_prefix}
BuildRoot:    %{l_buildroot}
BuildPreReq:  OpenPKG, openpkg >= 20040130, j2se14
PreReq:       OpenPKG, openpkg >= 20040130, j2se14
AutoReq:      no
AutoReqProv:  no

%description
    DiTAA is a small command-line utility that can convert diagrams
    drawn using ASCII art ('drawings' that contain characters that
    resemble lines like "|", "/", "-", etc), into proper bitmap
    graphics. DiTAA interprets ASCCI art as a series of open and closed
    shapes, but it also uses special markup syntax to increase the
    possibilities of shapes and symbols that can be rendered.

%track
    prog ditaa = {
        version   = %{V_dist}
        url       = http://prdownloads.sourceforge.net/ditaa/
        regex     = ditaa(__VER__)\.jar
    }

%prep
    %setup -q -c -T
    %setup -q -D -T -a 1

%build

%install
    rm -rf $RPM_BUILD_ROOT
    %{l_shtool} mkdir -f -p -m 755 \
        $RPM_BUILD_ROOT%{l_prefix}/bin \
        $RPM_BUILD_ROOT%{l_prefix}/libexec/ditaa \
        $RPM_BUILD_ROOT%{l_prefix}/share/ditaa
    %{l_shtool} install -c -m 644 \
        %{SOURCE ditaa%{V_dist}.jar} $RPM_BUILD_ROOT%{l_prefix}/libexec/ditaa/ditaa.jar
    ( echo "#!/bin/sh"
      echo "CLASSPATH=\"%{l_prefix}/libexec/j2se14/jre/lib\"; export CLASSPATH"
      echo "exec %{l_prefix}/bin/java -jar %{l_prefix}/libexec/ditaa/ditaa.jar \"\$@\""
    ) >ditaa
    cp -r ditaa%{V_dist}_manual/* $RPM_BUILD_ROOT%{l_prefix}/share/ditaa/
    %{l_shtool} install -c -m 755 \
        ditaa $RPM_BUILD_ROOT%{l_prefix}/bin/
    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT \
        %{l_files_std} \
        '%doc %{l_prefix}/share/ditaa/*' \
        '%doc %{l_prefix}/share/ditaa/*/*'

%files -f files

%clean
    rm -rf $RPM_BUILD_ROOT

