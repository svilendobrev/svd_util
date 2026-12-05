def grouper( a, *, n =3, comma =','):
    '12345 -> 12,345 i.e. same as {:,} (or :_) but for any str'
    return comma.join( [a[-i-n:-i or None] for i in reversed( range( 0,len(a),n)) ])

#vim:ts=4:sw=4:expandtab
