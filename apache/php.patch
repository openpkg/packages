--- php-4.3.2/ext/oci8/config.m4.dist	2003-07-01 09:55:33.000000000 +0200
+++ php-4.3.2/ext/oci8/config.m4	2003-07-01 0:56:01.000000000 +0200
@@ -100,7 +100,6 @@
       PHP_ADD_LIBRARY(clntsh, 1, OCI8_SHARED_LIBADD)
       PHP_ADD_LIBPATH($OCI8_DIR/lib, OCI8_SHARED_LIBADD)
       AC_DEFINE(HAVE_OCI8_ATTR_STATEMENT,1,[ ])
-      AC_DEFINE(HAVE_OCI8_SHARED_MODE,1,[ ])
 
       dnl These functions are only available in version >= 9.2
       PHP_CHECK_LIBRARY(clntsh, OCIEnvNlsCreate,
--- php-4.3.2/configure.dist	2003-07-01 13:52:41.000000000 +0200
+++ php-4.3.2/configure	2003-07-01 13:53:15.000000000 +0200
@@ -51349,10 +51349,6 @@
 #define HAVE_OCI8_ATTR_STATEMENT 1
 EOF
 
-      cat >> confdefs.h <<\EOF
-#define HAVE_OCI8_SHARED_MODE 1
-EOF
-
 
             
   save_old_LDFLAGS=$LDFLAGS
