##
##  fsl.pks -- OSSP fsl configuration for PKS
##

ident (pksd)/.+ q{
    prefix(
        prefix="%b %d %H:%M:%S %N <%L> $1[%P]: "
    ) 
    -> {
        debug: file(
            path="@l_prefix@/var/pks/pksd.log",
            append=1, perm=0644
        )
    }
};

