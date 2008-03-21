;;
;;  festival-init.scm -- Festival Initialization Procedure (language: Scheme)
;;

;;  server configuration
(set! server_log_file      '@l_prefix@/var/festival/festival.log)
(set! server_port          '1314)
(set! server_access_list   '("localhost\\.example\\.com" "localhost"))
(set! server_deny_list     nil)
(set! server_passwd        nil)
(set_server_safe_functions '(tts_return_to_client tts_text tts_textall Parameter.set tts_textasterisk))

;;  select default voice (given in the Festival priority order)
 (set! voice_default 'voice_kal_diphone)           ; American English male   (Diphone)
;(set! voice_default 'voice_cmu_us_bdl_arctic_hts) ; American English male   (HTS)
;(set! voice_default 'voice_cmu_us_jmk_arctic_hts) ; Canadian English male   (HTS)
;(set! voice_default 'voice_cmu_us_slt_arctic_hts) ; American English female (HTS)
;(set! voice_default 'voice_cmu_us_awb_arctic_hts) ; Scottish English male   (HTS)
;(set! voice_default 'voice_ked_diphone)           ; American English male   (Diphone)
;(set! voice_default 'voice_as_diphone)            ; American English female (Diphone/OGI)
;(set! voice_default 'voice_mwm5_diphone)          ; American English male   (Diphone/OGI)
;(set! voice_default 'voice_aec_diphone)           ; American English male   (Diphone/OGI)
;(set! voice_default 'voice_jph_diphone)           ; American English male   (Diphone/OGI)
;(set! voice_default 'voice_tll_diphone)           ; American English female (Diphone/OGI)
;(set! voice_default 'voice_ogirab_diphone)        ; British  English male   (Diphone/OGI)

