##
##  rpm-4.0.2.patch.feature -- Annotated patch file
##  Copyright (c) 2000-2003 The OpenPKG Project <http://www.openpkg.org/>
##  Copyright (c) 2000-2003 Ralf S. Engelschall <rse@engelschall.com>
##  Copyright (c) 2000-2003 Cable & Wireless <http://www.cw.com/>
##
##  This file assembles changes to existing RPM source files between
##  the original RedHat RPM and the OpenPKG RPM variant. It can be
##  automatically applied to a vanilla RedHat RPM source tree with the
##  'patch' tool to upgrade those files. Each patch snippet is annotated
##  with a short description.
##
##  Created on: 23-Sep-2001
##

+---------------------------------------------------------------------------
| In OpenPKG, the RPM package contains own local versions of the
| "patch" and "tar" tools, so we cannot accept hard-coded names here.
| Instead we expand a variable to allow us to direct RPM to our tools.
| Also we allow %setup and %patch macros whitespace-indented in %prep,
| because both in OpenPKG we both have all scripts indented and this
| way it is more flexible and clean.
| Additionally add support for splitted source directories, i.e.,
| source files alternatively can be placed into the spec directory and
| are picked up there, too.
+---------------------------------------------------------------------------
Index: build/parsePrep.c
--- build/parsePrep.c.dist	2003-08-12 10:04:17.000000000 +0200
+++ build/parsePrep.c	2003-08-12 10:15:47.000000000 +0200
@@ -76,6 +76,7 @@
     struct Source *sp;
     rpmCompressedMagic compressed = COMPRESSED_NOT;
     int urltype;
+    const char *patcher;
 
     for (sp = spec->sources; sp != NULL; sp = sp->next) {
 	if ((sp->flags & RPMBUILD_ISPATCH) && (sp->num == c)) {
@@ -87,7 +88,15 @@
 	return NULL;
     }
 
+#ifndef OPENPKG
     urlfn = rpmGetPath("%{_sourcedir}/", sp->source, NULL);
+#else
+    urlfn = rpmGetPath("%{_specdir}/", sp->source, NULL);
+    if (access(urlfn, F_OK) == -1) {
+        urlfn = _free(urlfn);
+        urlfn = rpmGetPath("%{_sourcedir}/", sp->source, NULL);
+    }
+#endif
 
     args[0] = '\0';
     if (db) {
@@ -124,6 +133,10 @@
 	/*@notreached@*/ break;
     }
 
+    patcher = rpmGetPath("%{_patchbin}", NULL);
+    if (strcmp(patcher, "%{_patchbin}") == 0)
+        patcher = "patch";
+
     if (compressed) {
 	const char *zipper = rpmGetPath(
 	    (compressed == COMPRESSED_BZIP2 ? "%{_bzip2bin}" : "%{_gzipbin}"),
@@ -131,22 +144,23 @@
 
 	sprintf(buf,
 		"echo \"Patch #%d (%s):\"\n"
-		"%s -d < %s | patch -p%d %s -s\n"
+		"%s -d < %s | %s -p%d %s -s\n"
 		"STATUS=$?\n"
 		"if [ $STATUS -ne 0 ]; then\n"
 		"  exit $STATUS\n"
 		"fi",
 		c, /*@-unrecog@*/ (const char *) basename(fn), /*@=unrecog@*/
 		zipper,
-		fn, strip, args);
+		fn, patcher, strip, args);
 	zipper = _free(zipper);
     } else {
 	sprintf(buf,
 		"echo \"Patch #%d (%s):\"\n"
-		"patch -p%d %s -s < %s", c, (const char *) basename(fn),
-		strip, args, fn);
+		"%s -p%d %s -s < %s", c, (const char *) basename(fn),
+		patcher, strip, args, fn);
     }
 
+    patcher = _free(patcher);
     urlfn = _free(urlfn);
     return buf;
 }
@@ -171,6 +185,7 @@
     struct Source *sp;
     rpmCompressedMagic compressed = COMPRESSED_NOT;
     int urltype;
+    const char *tar;
 
     for (sp = spec->sources; sp != NULL; sp = sp->next) {
 	if ((sp->flags & RPMBUILD_ISSOURCE) && (sp->num == c)) {
@@ -182,7 +197,15 @@
 	return NULL;
     }
 
+#ifndef OPENPKG
     urlfn = rpmGetPath("%{_sourcedir}/", sp->source, NULL);
+#else
+    urlfn = rpmGetPath("%{_specdir}/", sp->source, NULL);
+    if (access(urlfn, F_OK) == -1) {
+        urlfn = _free(urlfn);
+        urlfn = rpmGetPath("%{_sourcedir}/", sp->source, NULL);
+    }
+#endif
 
     /*@-internalglobs@*/ /* FIX: shrug */
     taropts = ((rpmIsVerbose() && !quietly) ? "-xvvf" : "-xf");
@@ -228,6 +251,10 @@
 	/*@notreached@*/ break;
     }
 
+    tar = rpmGetPath("%{_tarbin}", NULL);
+    if (strcmp(tar, "%{_tarbin}") == 0)
+        tar = "tar";
+
     if (compressed != COMPRESSED_NOT) {
 	const char *zipper;
 	int needtar = 1;
@@ -254,8 +281,13 @@
 	zipper = _free(zipper);
 	*t++ = ' ';
 	t = stpcpy(t, fn);
-	if (needtar)
-	    t = stpcpy( stpcpy( stpcpy(t, " | tar "), taropts), " -");
+	if (needtar) {
+	    t = stpcpy(t, " | ");
+            t = stpcpy(t, tar);
+            t = stpcpy(t, " ");
+            t = stpcpy(t, taropts);
+            t = stpcpy(t, " -");
+        }
 	t = stpcpy(t,
 		"\n"
 		"STATUS=$?\n"
@@ -264,11 +296,12 @@
 		"fi");
     } else {
 	buf[0] = '\0';
-	t = stpcpy( stpcpy(buf, "tar "), taropts);
+	t = stpcpy( stpcpy(buf, tar), taropts);
 	*t++ = ' ';
 	t = stpcpy(t, fn);
     }
 
+    tar = _free(tar);
     urlfn = _free(urlfn);
     return buf;
 }
@@ -584,12 +617,15 @@
     saveLines = splitString(getStringBuf(sb), strlen(getStringBuf(sb)), '\n');
     /*@-usereleased@*/
     for (lines = saveLines; *lines; lines++) {
+        char *cp;
+        for (cp = *lines; *cp == ' ' || *cp == '\t'; cp++)
+            ;
 	res = 0;
 /*@-boundsread@*/
-	if (! strncmp(*lines, "%setup", sizeof("%setup")-1)) {
-	    res = doSetupMacro(spec, *lines);
-	} else if (! strncmp(*lines, "%patch", sizeof("%patch")-1)) {
-	    res = doPatchMacro(spec, *lines);
+	if (! strncmp(cp, "%setup", sizeof("%setup")-1)) {
+	    res = doSetupMacro(spec, cp);
+	} else if (! strncmp(cp, "%patch", sizeof("%patch")-1)) {
+	    res = doPatchMacro(spec, cp);
 	} else {
 	    appendLineStringBuf(spec->prep, *lines);
 	}
+---------------------------------------------------------------------------
| Not everything on a system is RPM based (for instance OpenPKG is
| just an add-on to the system), so do not assume we can just require
| a package to provide "/bin/sh".
+---------------------------------------------------------------------------
Index: build/parseScript.c
--- build/parseScript.c.dist	2003-08-12 10:17:09.000000000 +0200
+++ build/parseScript.c	2003-08-12 10:17:10.000000000 +0200
@@ -261,6 +261,7 @@
     stripTrailingBlanksStringBuf(sb);
     p = getStringBuf(sb);
 
+    if (progArgv[0] != NULL && strcmp(progArgv[0], "/bin/sh") != 0)
     (void) addReqProv(spec, pkg->header, (tagflags | RPMSENSE_INTERP), progArgv[0], NULL, 0);
 
     /* Trigger script insertion is always delayed in order to */
+---------------------------------------------------------------------------
| RPM has two platform id canonicalizations: hard-coded ones in the
| "rpm" program and defined ones in the rpmrc files. The hard-coded
| ones make the defined ones inconsistent. Additionally in OpenPKG we
| know exactly what we do. So disable the hard-coded canonicalizations
| and use only the defined ones. The only thing we do inside "rpm" is
| to reduce the platform version to major and minor version numbers in
| order to simplify the "rpmrc" files.
+---------------------------------------------------------------------------
Index: lib/rpmrc.c
--- lib/rpmrc.c.dist	2003-08-12 10:18:17.000000000 +0200
+++ lib/rpmrc.c	2003-08-12 10:25:41.000000000 +0200
@@ -1082,6 +1082,26 @@
 	rc = uname(&un);
 	if (rc < 0) return;
 
+#ifdef OPENPKG
+    {
+        char *cp;
+        char *cpR;
+        int n;
+        cpR = un.release;
+        if ((n = strcspn(cpR, "0123456789")) > 0)
+            cpR += n;
+        if ((n = strspn(cpR,"0123456789.")) > 0) {
+            /* terminate after "N.N.N...." prefix */
+            cpR[n] = '\0';
+            /* shorten to "N.N" if longer */
+            if ((cp = strchr(cpR, '.')) != NULL) {
+                if ((cp = strchr(cp+1, '.')) != NULL)
+                    *cp = '\0';
+            }
+            strcat(un.sysname, cpR);
+        }
+    }
+#else /* OPENPKG */
 #if !defined(__linux__)
 #ifdef SNI
 	/* USUALLY un.sysname on sinix does start with the word "SINIX"
@@ -1298,6 +1318,7 @@
 	    }
 	}
 #	endif
+#endif /* OPENPKG */
 
 	/* the uname() result goes through the arch_canon table */
 	canon = lookupInCanonTable(un.machine,
+---------------------------------------------------------------------------
| Add support for splitted source directories, i.e., source files
| alternatively can be placed into the spec directory and are picked
| up there, too.
+---------------------------------------------------------------------------
Index: build/build.c
--- build/build.c.dist	2003-08-12 10:25:49.000000000 +0200
+++ build/build.c	2003-08-12 10:27:24.000000000 +0200
@@ -33,7 +33,15 @@
 
     for (p = spec->sources; p != NULL; p = p->next) {
 	if (! (p->flags & RPMBUILD_ISNO)) {
+#ifndef OPENPKG
 	    const char *fn = rpmGetPath("%{_sourcedir}/", p->source, NULL);
+#else
+	    const char *fn = rpmGetPath("%{_specdir}/", p->source, NULL);
+        if (access(fn, F_OK) == -1) {
+            fn = _free(fn);
+	        fn = rpmGetPath("%{_sourcedir}/", p->source, NULL);
+        }
+#endif
 	    rc = Unlink(fn);
 	    fn = _free(fn);
 	}
@@ -42,7 +50,15 @@
     for (pkg = spec->packages; pkg != NULL; pkg = pkg->next) {
 	for (p = pkg->icon; p != NULL; p = p->next) {
 	    if (! (p->flags & RPMBUILD_ISNO)) {
+#ifndef OPENPKG
 		const char *fn = rpmGetPath("%{_sourcedir}/", p->source, NULL);
+#else
+		const char *fn = rpmGetPath("%{_specdir}/", p->source, NULL);
+        if (access(fn, F_OK) == -1) {
+            fn = _free(fn);
+		    fn = rpmGetPath("%{_sourcedir}/", p->source, NULL);
+        }
+#endif
 		rc = Unlink(fn);
 		fn = _free(fn);
 	    }

+---------------------------------------------------------------------------
| Add support for splitted source directories, i.e., source files
| alternatively can be placed into the spec directory and are picked
| up there, too. Also add support for Provides headers in source RPMs.
+---------------------------------------------------------------------------
Index: build/files.c
--- build/files.c.dist	2003-08-12 10:27:40.000000000 +0200
+++ build/files.c	2003-08-12 10:35:18.000000000 +0200
@@ -2183,6 +2183,9 @@
 	case RPMTAG_CHANGELOGTEXT:
 	case RPMTAG_URL:
 	case HEADER_I18NTABLE:
+	case RPMTAG_PROVIDENAME:
+	case RPMTAG_PROVIDEVERSION:
+	case RPMTAG_PROVIDEFLAGS:
 	    if (ptr)
 		(void)headerAddEntry(spec->sourceHeader, tag, type, ptr, count);
 	    /*@switchbreak@*/ break;
@@ -2253,8 +2256,20 @@
 	}
 
       {	const char * sfn;
+#ifndef OPENPKG
 	sfn = rpmGetPath( ((srcPtr->flags & RPMBUILD_ISNO) ? "!" : ""),
 		"%{_sourcedir}/", srcPtr->source, NULL);
+#else
+        const char *sfn2;
+	sfn2 = rpmGetPath("%{_specdir}/", srcPtr->source, NULL);
+        if (access(sfn2, F_OK) == 0)
+	    sfn = rpmGetPath( ((srcPtr->flags & RPMBUILD_ISNO) ? "!" : ""),
+                "%{_specdir}/", srcPtr->source, NULL);
+        else
+	    sfn = rpmGetPath( ((srcPtr->flags & RPMBUILD_ISNO) ? "!" : ""),
+                "%{_sourcedir}/", srcPtr->source, NULL);
+        sfn2 = _free(sfn2);
+#endif
 	appendLineStringBuf(sourceFiles, sfn);
 	sfn = _free(sfn);
       }
@@ -2263,8 +2278,20 @@
     for (pkg = spec->packages; pkg != NULL; pkg = pkg->next) {
 	for (srcPtr = pkg->icon; srcPtr != NULL; srcPtr = srcPtr->next) {
 	    const char * sfn;
+#ifndef OPENPKG
 	    sfn = rpmGetPath( ((srcPtr->flags & RPMBUILD_ISNO) ? "!" : ""),
 		"%{_sourcedir}/", srcPtr->source, NULL);
+#else
+            const char *sfn2;
+	    sfn2 = rpmGetPath("%{_specdir}/", srcPtr->source, NULL);
+        if (access(sfn2, F_OK) == 0)
+	    sfn = rpmGetPath( ((srcPtr->flags & RPMBUILD_ISNO) ? "!" : ""),
+                "%{_specdir}/", srcPtr->source, NULL);
+        else
+	    sfn = rpmGetPath( ((srcPtr->flags & RPMBUILD_ISNO) ? "!" : ""),
+                "%{_sourcedir}/", srcPtr->source, NULL);
+        sfn2 = _free(sfn2);
+#endif
 	    appendLineStringBuf(sourceFiles, sfn);
 	    sfn = _free(sfn);
 	}

+---------------------------------------------------------------------------
| Add support for splitted source directories, i.e., source files
| alternatively can be placed into the spec directory and are picked
| up there, too.
+---------------------------------------------------------------------------
Index: build/parsePreamble.c
--- build/parsePreamble.c.dist	2003-08-12 10:32:09.000000000 +0200
+++ build/parsePreamble.c	2003-08-12 10:34:18.000000000 +0200
@@ -366,7 +366,15 @@
     size_t nb, iconsize;
 
     /* XXX use rpmGenPath(rootdir, "%{_sourcedir}/", file) for icon path. */
+#ifndef OPENPKG
     fn = rpmGetPath("%{_sourcedir}/", file, NULL);
+#else
+    fn = rpmGetPath("%{_specdir}/", file, NULL);
+    if (access(fn, F_OK) == -1) {
+        fn = _free(fn);
+        fn = rpmGetPath("%{_sourcedir}/", file, NULL);
+    }
+#endif
 
     fd = Fopen(fn, "r.ufdio");
     if (fd == NULL || Ferror(fd)) {

+---------------------------------------------------------------------------
| Add support for splitted source directories, i.e., source files
| alternatively can be placed into the spec directory and are picked
| up there, too.
+---------------------------------------------------------------------------
Index: build/spec.c
--- build/spec.c.dist	2003-08-12 10:35:48.000000000 +0200
+++ build/spec.c	2003-08-12 10:36:20.000000000 +0200
@@ -334,7 +334,15 @@
 
     if (tag != RPMTAG_ICON) {
 	/*@-nullpass@*/		/* LCL: varargs needs null annotate. */
+#ifndef OPENPKG
 	const char *body = rpmGetPath("%{_sourcedir}/", p->source, NULL);
+#else
+	const char *body = rpmGetPath("%{_specdir}/", p->source, NULL);
+    if (access(body, F_OK) == -1) {
+        body = _free(body);
+	    body = rpmGetPath("%{_sourcedir}/", p->source, NULL);
+    }
+#endif
 	/*@=nullpass@*/
 
 	sprintf(buf, "%s%d",
+---------------------------------------------------------------------------
| Relocate rpmrc file to SYSCONFIGDIR which is the standard place for
| OpenPKG configuration files
+---------------------------------------------------------------------------
--- configure.ac.dist	2003-08-14 14:28:05.000000000 +0200
+++ configure.ac	2003-08-18 13:44:32.000000000 +0200
@@ -1215,12 +1216,12 @@
 	[Colon separated paths of macro files to read.])
 AC_SUBST(MACROFILES)
 
-LIBRPMRC_FILENAME="${RPMCONFIGDIR}/rpmrc"
+LIBRPMRC_FILENAME="${SYSCONFIGDIR}/rpmrc"
 AC_DEFINE_UNQUOTED(LIBRPMRC_FILENAME, "$LIBRPMRC_FILENAME",
 	[Full path to rpmrc configuration file (usually /usr/lib/rpm/rpmrc)])
 AC_SUBST(LIBRPMRC_FILENAME)
 
-VENDORRPMRC_FILENAME="${RPMCONFIGDIR}/${RPMCANONVENDOR}/rpmrc"
+VENDORRPMRC_FILENAME="${SYSCONFIGDIR}/${RPMCANONVENDOR}/rpmrc"
 AC_DEFINE_UNQUOTED(VENDORRPMRC_FILENAME, "$VENDORRPMRC_FILENAME",
        [Full path to vendor rpmrc configuration file (usually /usr/lib/rpm/vendor/rpmrc)])
 AC_SUBST(VENDORRPMRC_FILENAME)
+---------------------------------------------------------------------------
| chose paths relative to prefix macro instead of using
| a compile time constant
+---------------------------------------------------------------------------
--- macros.in.dist	2003-07-02 21:20:52.000000000 +0200
+++ macros.in	2003-08-14 14:14:30.000000000 +0200
@@ -111,7 +111,7 @@
 #	Path to script that creates debug symbols in a /usr/lib/debug
 #	shadow tree.
 %__debug_install_post   \
-   @RPMCONFIGDIR@/find-debuginfo.sh %{_builddir}/%{?buildsubdir}\
+   %{l_prefix}/lib/openpkg/find-debuginfo.sh %{_builddir}/%{?buildsubdir}\
 %{nil}
 
 #	Template for debug information sub-package.
@@ -131,7 +131,7 @@
 %endif\
 %{nil}
 
-%_defaultdocdir		%{_usr}/doc
+%_defaultdocdir		%{l_prefix}/doc
 
 #	The path to the gzip executable (legacy, use %{__gzip} instead).
 %_gzipbin		%{__gzip}
@@ -305,7 +305,7 @@
 # Returns list of unpackaged files, i.e. files in $RPM_BUILD_ROOT not packaged.
 #
 # Note: Disable (by commenting out) for legacy compatibility.
-%__check_files         @RPMCONFIGDIR@/check-files %{buildroot}
+#__check_files         %{l_prefix}/lib/openpkg/check-files %{buildroot}
 
 #
 # Should unpackaged files in a build root terminate a build?
@@ -329,8 +329,8 @@
 # Note: Used iff _use_internal_dependency_generator is zero.
 #%__find_provides	@RPMCONFIGDIR@/rpmdeps --provides
 #%__find_requires	@RPMCONFIGDIR@/rpmdeps --requires
-%__find_provides	@RPMCONFIGDIR@/find-provides
-%__find_requires	@RPMCONFIGDIR@/find-requires
+%__find_provides	%{l_prefix}/lib/openpkg/find-provides
+%__find_requires	%{l_prefix}/lib/openpkg/find-requires
 #%__find_conflicts	???
 #%__find_obsoletes	???
 
@@ -338,16 +338,16 @@
 # Path to scripts to autogenerate per-interpreter package dependencies,
 #
 # Note: Used iff _use_internal_dependency_generator is non-zero. The
-# helpers are also used by @RPMCONFIGDIR@/rpmdeps {--provides|--requires).
+# helpers are also used by %{l_prefix}/lib/openpkg/rpmdeps {--provides|--requires).
 #%__perl_provides	/usr/lib/rpm/perldeps --provides
 #%__perl_requires	/usr/lib/rpm/perldeps --requires
-%__perl_provides	@RPMCONFIGDIR@/perl.prov
-%__perl_requires	@RPMCONFIGDIR@/perl.req
+%__perl_provides	%{l_prefix}/lib/openpkg/perl.prov
+%__perl_requires	%{l_prefix}/lib/openpkg/perl.req
 
 #
 # fixowner, fixgroup, and fixperms are run at the end of hardcoded setup
 # These macros are necessary only for legacy compatibility, and have moved
-# to per-platform macro configuration (i.e. @RPMCONFIGDIR@/<arch>-<os>/macros)
+# to per-platform macro configuration (i.e. %{l_prefix}/lib/openpkg/<arch>-<os>/macros)
 #
 # Note: These are no longer enabled by default.
 #%__id_u		@__ID_U@
@@ -1099,7 +1099,7 @@
 # ...
 # %files -f %{name}.lang
 #
-%find_lang	@RPMCONFIGDIR@/find-lang.sh %{buildroot}
+%find_lang	%{l_prefix}/lib/openpkg/find-lang.sh %{buildroot}
 
 # \endverbatim
 #*/
+---------------------------------------------------------------------------
+ re-enable legacy CLI behaviour
+---------------------------------------------------------------------------
--- rpmpopt.in.dist	2003-08-18 16:31:50.000000000 +0200
+++ rpmpopt.in	2003-08-18 16:33:18.000000000 +0200
@@ -148,27 +148,27 @@
 #
 # XXX popt exec parsing doesn't honor POPT_ARGFLAG_ONEDASH
 # XXX Build mode aliases, removed in rpm-4.1.
-#rpm	exec --bp		rpmb -bp
-#rpm	exec --bc		rpmb -bc
-#rpm	exec --bi		rpmb -bi
-#rpm	exec --bl		rpmb -bl
-#rpm	exec --ba		rpmb -ba
-#rpm	exec --bb		rpmb -bb
-#rpm	exec --bs		rpmb -bs
-#rpm	exec --tp		rpmb -tp
-#rpm	exec --tc		rpmb -tc
-#rpm	exec --ti		rpmb -ti
-#rpm	exec --tl		rpmb -tl
-#rpm	exec --ta		rpmb -ta
-#rpm	exec --tb		rpmb -tb
-#rpm	exec --ts		rpmb -ts
-#rpm	exec --rebuild		rpmb --rebuild
-#rpm	exec --recompile	rpmb --recompile
-#rpm	exec --clean		rpmb --clean
-#rpm	exec --rmsource		rpmb --rmsource
-#rpm	exec --rmspec		rpmb --rmspec
-#rpm	exec --target		rpmb --target
-#rpm	exec --short-circuit	rpmb --short-circuit
+rpm	exec --bp		rpmb -bp
+rpm	exec --bc		rpmb -bc
+rpm	exec --bi		rpmb -bi
+rpm	exec --bl		rpmb -bl
+rpm	exec --ba		rpmb -ba
+rpm	exec --bb		rpmb -bb
+rpm	exec --bs		rpmb -bs
+rpm	exec --tp		rpmb -tp
+rpm	exec --tc		rpmb -tc
+rpm	exec --ti		rpmb -ti
+rpm	exec --tl		rpmb -tl
+rpm	exec --ta		rpmb -ta
+rpm	exec --tb		rpmb -tb
+rpm	exec --ts		rpmb -ts
+rpm	exec --rebuild		rpmb --rebuild
+rpm	exec --recompile	rpmb --recompile
+rpm	exec --clean		rpmb --clean
+rpm	exec --rmsource		rpmb --rmsource
+rpm	exec --rmspec		rpmb --rmspec
+rpm	exec --target		rpmb --target
+rpm	exec --short-circuit	rpmb --short-circuit
 
 rpm	exec --initdb		rpmd --initdb
 rpm	exec --rebuilddb	rpmd --rebuilddb
