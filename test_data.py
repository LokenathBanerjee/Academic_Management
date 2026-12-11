"""Validate generated records without a running database."""
from generate_data import tables

def test():
    expected=[3,65,6,130,1300,130]
    assert [len(rows) for _,rows in tables.values()]==expected
    d,s,c,e,a,r=[rows for _,rows in tables.values()]
    assert all(x[3] in {y[0] for y in d} for x in s)
    assert len({(x[1],x[2]) for x in e})==130
    assert all(x[1] in {y[0] for y in s} and x[2] in {y[0] for y in c} for x in e)
    assert len({(x[1],x[2]) for x in a})==1300
    assert all(x[1] in {y[0] for y in e} for x in a+r)
    assert all(0<=x[2]<=100 for x in r)
    print('Dataset checks passed: 1,634 records.')
if __name__=='__main__': test()
