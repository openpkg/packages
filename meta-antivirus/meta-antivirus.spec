##
##  meta-antivirus.spec -- OpenPKG RPM Package Specification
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
Name:         meta-antivirus
Summary:      OpenPKG Meta Package: AntiVirus
URL:          -
Vendor:       The OpenPKG Project
Packager:     OpenPKG Foundation e.V.
Distribution: OpenPKG Community
Class:        EVAL
Group:        Meta
License:      -
Version:      0
Release:      20061013

#   build information
Prefix:       %{l_prefix}
BuildRoot:    %{l_buildroot}
BuildPreReq:  OpenPKG, openpkg >= 20040130
PreReq:       OpenPKG, openpkg >= 20040130
PreReq:       clamav
PreReq:       uvscan
PreReq:       sav
PreReq:       fprot
PreReq:       bdc
AutoReq:      no
AutoReqProv:  no

%description
    This is the OpenPKG Meta Package for AntiVirus. Installing this and its
    referenced packages ensures that all essential packages for working
    with antivirus scanners are available on a particular platform.

    It references the following packages:
    - clamav (Clam Anti-Virus)
    - uvscan (McAfee Anti-Virus)
    - sav    (Sophos Anti-Virus)
    - fprot  (F-Prot Anti-Virus)
    - bdc    (Bitdefender Anti-Virus)

%track
    prog meta-antivirus = {
        disabled
        comment   = "this is a meta-package without any vendor sources"
        url       = http://www.openpkg.org/
        regex     = .*
    }

%prep

%build

%install

%files

%clean

