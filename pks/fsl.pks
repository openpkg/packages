##
##  fsl.pks -- OSSP fsl configuration
##

ident (pksd)/.+ q{
    prefix(
        prefix="%b %d %H:%M:%S %N <%L> $1[%P]: "
    )
    -> {
        debug: file(
            path="@l_prefix@/var/pks/pksd.log",
            perm=0644
        )
    }
};

