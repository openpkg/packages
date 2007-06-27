##
##  j2se.spec -- OpenPKG RPM Package Specification
##  Copyright (c) 2000-2007 OpenPKG Foundation e.V. <http://openpkg.net/>
##  Copyright (c) 2000-2007 Ralf S. Engelschall <http://engelschall.com/>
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
%define       V_base    1.5.0
%define       V_openpkg 1.5.0.12
%define       V_sundist 1_5_0_12
%define       V_sunfsys 1.5.0_12
%define       V_sunsupp 1_5_0
%define       V_bsddist 1.5.0_07-b01
%define       V_bsdfsys 1.5.0_07

#   package information
Name:         j2se
Summary:      Java 2 Platform, Standard Edition (J2SE)
URL:          http://java.sun.com/javase/
Vendor:       Sun Microsystems, Inc.
Packager:     OpenPKG Foundation e.V.
Distribution: OpenPKG Community
Class:        EVAL
Group:        Language
License:      Commercial
Version:      %{V_openpkg}
Release:      20070627

#   package options
%option       with_demo     no
%option       with_docs     no
%option       with_jce      no

#   list of sources
Source0:      http://java.sun.com/javase/::/jdk-%{V_sundist}-linux-i586.bin
Source1:      http://java.sun.com/javase/::/jdk-%{V_sundist}-linux-amd64.bin
Source2:      http://java.sun.com/javase/::/jdk-%{V_sundist}-solaris-sparc.sh
Source3:      http://java.sun.com/javase/::/jdk-%{V_sundist}-solaris-sparcv9.sh
Source4:      http://java.sun.com/javase/::/jdk-%{V_sundist}-solaris-i586.sh
Source5:      http://java.sun.com/javase/::/jdk-%{V_sundist}-solaris-amd64.sh
Source6:      http://java.sun.com/javase/::/jdk-%{V_sunsupp}-doc.zip
Source7:      http://java.sun.com/javase/::/jce_policy-%{V_sunsupp}.zip
Source8:      http://www.freebsdfoundation.org/downloads/java.shtml::/diablo-caffe-freebsd6-i386-%{V_bsddist}.tar.bz2
Source9:      http://www.freebsdfoundation.org/downloads/java.shtml::/diablo-caffe-freebsd6-amd64-%{V_bsddist}.tar.bz2
Source10:     rc.j2se
%NoSource     0
%NoSource     1
%NoSource     2
%NoSource     3
%NoSource     4
%NoSource     5
%NoSource     6
%NoSource     7
%NoSource     8
%NoSource     9

#   build information
Prefix:       %{l_prefix}
BuildRoot:    %{l_buildroot}
BuildPreReq:  OpenPKG, openpkg >= 20060823
PreReq:       OpenPKG, openpkg >= 20060823
%if "%{with_docs}" == "yes" || "%{with_jce}" == "yes"
BuildPreReq:  infozip
%endif
AutoReq:      no
AutoReqProv:  no
Provides:     JDK, JRE
Conflicts:    j2se14

%description
    The Sun Java 2 Platform Standard Edition (J2SE) 5.0 contains both
    the Java Development Kit (JDK) and Java Runtime Environment (JRE).
    The premier solution for rapidly developing and deploying mission-
    critical, enterprise applications, J2SE provides the essential
    compiler, tools, runtimes, and APIs for writing, deploying, and
    running applets and applications in the Java programming language.

%track
    prog j2se = {
        version   = %{V_sundist}
        url       = http://java.sun.com/j2se/%{V_base}/download.jsp
        regex     = jre-(__VER__)-
    }

%prep
    %setup -q -c j2se -T

%build

%install
    rm -rf $RPM_BUILD_ROOT

    #   select vendor source
    pkgfile1=""
    pkgfile2=""
    docsfile="%{SOURCE jdk-%{V_sunsupp}-doc.zip}"
    cryptfile="%{SOURCE jce_policy-%{V_sunsupp}.zip}"
    pkgdir="%{V_sunfsys}"
    case "%{l_platform -t}" in
        i?86-freebsd[456]* )
            pkgfile1="%{SOURCE diablo-caffe-freebsd6-i386-%{V_bsddist}.tar.bz2}"
            pkgdir="diablo-jdk%{V_bsdfsys}"
            ;;
        amd64-freebsd[456]* )
            pkgfile1="%{SOURCE diablo-caffe-freebsd6-amd64-%{V_bsddist}.tar.bz2}"
            pkgdir="diablo-jdk%{V_bsdfsys}"
            ;;
        i?86-linux2.[2-6]* )
            pkgfile1="%{SOURCE jdk-%{V_sundist}-linux-i586.bin}"
            pkgdir="jdk%{V_sunfsys}"
            ;;
        amd64-linux2.[2-6]* )
            pkgfile1="%{SOURCE jdk-%{V_sundist}-linux-i586.bin}"
            pkgfile2="%{SOURCE jdk-%{V_sundist}-linux-amd64.bin}"
            pkgdir="jdk%{V_sunfsys}"
            ;;
        sun4u-sunos5.[6-9]* | sun4[uv]-sunos5.10 )
            pkgfile1="%{SOURCE jdk-%{V_sundist}-solaris-sparc.sh}"
            pkgfile2="%{SOURCE jdk-%{V_sundist}-solaris-sparcv9.sh}"
            pkgdir="jdk%{V_sunfsys}"
            ;;
        i?86-sunos5.[6-9]* | i?86-sunos5.10 )
            pkgfile1="%{SOURCE jdk-%{V_sundist}-solaris-i586.sh}"
            pkgdir="jdk%{V_sunfsys}"
            ;;
        amd64-sunos5.[6-9]* | amd64-sunos5.10 )
            pkgfile1="%{SOURCE jdk-%{V_sundist}-solaris-i586.sh}"
            pkgfile2="%{SOURCE jdk-%{V_sundist}-solaris-amd64.sh}"
            pkgdir="jdk%{V_sunfsys}"
            ;;
    esac
    if [ ".$pkgfile1" = . ]; then
        echo "Sorry, unsupported architecture '%{l_platform -t}'" 1>&2
        exit 1
    fi

    #   create installation tree
    %{l_shtool} mkdir -f -p -m 755 \
        $RPM_BUILD_ROOT%{l_prefix}/bin \
        $RPM_BUILD_ROOT%{l_prefix}/cgi \
        $RPM_BUILD_ROOT%{l_prefix}/etc/rc.d \
        $RPM_BUILD_ROOT%{l_prefix}/libexec/j2se \
        $RPM_BUILD_ROOT%{l_prefix}/man/man1

    #   unpack vendor distribution
    (   umask 022
        cd $RPM_BUILD_ROOT%{l_prefix}/libexec
        HOME=$RPM_BUILD_ROOT%{l_prefix}/libexec/j2se
        case "%{l_platform -t}" in
            i?86-freebsd[456]* )
                %{l_bzip2} -d -c $pkgfile1 | %{l_tar} xf -
                ;;
            amd64-freebsd[456]* )
                %{l_bzip2} -d -c $pkgfile1 | %{l_tar} xf -
                ;;
            i?86-linux2.[2-6]* | i?86-freebsd[456]* )
                echo "yes" | sh $pkgfile1 >COPYING.32
                ;;
            amd64-linux2.[2-6]* )
                echo "yes" | sh $pkgfile1 >COPYING.32
                echo "yes" | sh $pkgfile2 >COPYING.64
                ;;
            sun4u-sunos5.[6-9]* | sun4[uv]-sunos5.10 )
                echo "yes" | sh $pkgfile1 >COPYING.32 && \
                echo "yes" | sh $pkgfile2 >COPYING.64
                ;;
            i?86-sunos5.[6-9]* | i?86-sunos5.10 )
                echo "yes" | sh $pkgfile1 >COPYING.32
                ;;
            amd64-sunos5.[6-9]* | amd64-sunos5.10 )
                echo "yes" | sh $pkgfile1 >COPYING.32
                echo "yes" | sh $pkgfile2 >COPYING.64
                ;;
            * ) false
                ;;
        esac
        if [ $? != 0 ]; then
            echo "ERROR: unpacking failed" 1>&2
            exit 1
        fi
        mv $pkgdir/* j2se/
        mv COPYING.* j2se/
        rmdir $pkgdir
    ) || exit $?

    #   fix vendor distribution
    (   cd $RPM_BUILD_ROOT%{l_prefix}/libexec/j2se/bin
        find . -type f -print | xargs chmod u+w
        cd $RPM_BUILD_ROOT%{l_prefix}/libexec/j2se/jre/bin
        find . -type f -print | xargs chmod u+w
        case "%{l_platform -t}" in
            sun4u-sunos5.[6-9]* | sun4[uv]-sunos5.10 )
                cd $RPM_BUILD_ROOT%{l_prefix}/libexec/j2se/bin/sparcv9
                find . -type f -print | xargs chmod u+w
                cd $RPM_BUILD_ROOT%{l_prefix}/libexec/j2se/jre/bin/sparcv9
                find . -type f -print | xargs chmod u+w
                ;;
        esac
    ) || exit $?

    #   move man pages to a canonical location
    if [ -d $RPM_BUILD_ROOT%{l_prefix}/libexec/j2se/man/man1 ]; then
        mv $RPM_BUILD_ROOT%{l_prefix}/libexec/j2se/man/man1/* \
           $RPM_BUILD_ROOT%{l_prefix}/man/man1/
    elif [ -d $RPM_BUILD_ROOT%{l_prefix}/libexec/j2se/man/sman1 ]; then
        mv $RPM_BUILD_ROOT%{l_prefix}/libexec/j2se/man/sman1/* \
           $RPM_BUILD_ROOT%{l_prefix}/man/man1/
    fi
    rm -rf $RPM_BUILD_ROOT%{l_prefix}/libexec/j2se/man 2>/dev/null || true

    #   conditionally rename conflicting man pages
    for manpage in kinit.1 klist.1 ktab.1; do
        if [ -f $RPM_BUILD_ROOT%{l_prefix}/man/man1/$manpage ]; then
        mv $RPM_BUILD_ROOT%{l_prefix}/man/man1/$manpage \
           $RPM_BUILD_ROOT%{l_prefix}/man/man1/j2se-$manpage
        fi
    done

    #   remove GNOME and other irrelevant files
    rm -rf $RPM_BUILD_ROOT%{l_prefix}/libexec/j2se/.gnome
    rm -rf $RPM_BUILD_ROOT%{l_prefix}/libexec/j2se/.icons

    #   conditionally remove demo
%if "%{with_demo}" == "no"
    rm -rf $RPM_BUILD_ROOT%{l_prefix}/libexec/j2se/demo 2>/dev/null || true
%endif

    #   conditionally install docs
%if "%{with_docs}" == "yes"
    unzip -q $docsfile
    mv docs $RPM_BUILD_ROOT%{l_prefix}/libexec/j2se/
%endif

    #   install Java Cryptography Extension (JCE) Unlimited Strength Jurisdiction Policy
    #   under confirmation of the US Export Administration Regulations (EAR)
%if "%{with_jce}" == "yes"
    unzip -q $cryptfile
    cp jce/COPYRIGHT.html $RPM_BUILD_ROOT%{l_prefix}/libexec/j2se/JCE_COPYRIGHT.html
    cp jce/README.txt $RPM_BUILD_ROOT%{l_prefix}/libexec/j2se/JCE_README.txt
    cp -f jce/US_export_policy.jar $RPM_BUILD_ROOT%{l_prefix}/libexec/j2se/jre/lib/security/
    cp -f jce/local_policy.jar $RPM_BUILD_ROOT%{l_prefix}/libexec/j2se/jre/lib/security/
%endif

    #   link developer binaries
    ( cd $RPM_BUILD_ROOT%{l_prefix}/bin
      for bin in ControlPanel HtmlConverter appletviewer apt extcheck \
          idlj jar jarsigner java javac javadoc javah javap javaws \
          jconsole jdb jinfo jmap jps jsadebugd jstack jstat jstatd \
          keytool native2ascii orbd pack200 policytool rmic rmid \
          rmiregistry serialver servertool tnameserv unpack200; do
          ln -s %{l_prefix}/libexec/j2se/bin/$bin .
      done
    ) || exit $?
    ( cd $RPM_BUILD_ROOT%{l_prefix}/cgi
      ln -s ../libexec/j2se/jdk%{V_sunfsys}/bin/java-rmi.cgi java-rmi.cgi
    ) || exit $?

    #   install run command script
    %{l_shtool} install -c -m 755 %{l_value -s -a} \
        %{SOURCE rc.j2se} $RPM_BUILD_ROOT%{l_prefix}/etc/rc.d/

    #   determine installation files
    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT %{l_files_std}

%files -f files

%clean
    rm -rf $RPM_BUILD_ROOT

