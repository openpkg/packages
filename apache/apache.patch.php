Security Fix (CVE-2006-4625)

Index: Zend/zend_ini.c
--- Zend/zend_ini.c.orig	2006-09-06 10:54:44 +0200
+++ Zend/zend_ini.c	2006-11-03 08:46:12 +0100
@@ -235,7 +235,8 @@
 	char *duplicate;
 	TSRMLS_FETCH();
 
-	if (zend_hash_find(EG(ini_directives), name, name_length, (void **) &ini_entry)==FAILURE) {
+	if (zend_hash_find(EG(ini_directives), name, name_length, (void **) &ini_entry)==FAILURE ||
+	    (stage == ZEND_INI_STAGE_RUNTIME && (ini_entry->modifiable & ZEND_INI_USER)==0)) {
 		return FAILURE;
 	}
 
