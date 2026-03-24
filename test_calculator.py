import pytest 
 
@pytest.mark.parametrize("a,b,result",[ 
    (2,3,7), 
    (5,5,10), 
    (10,2,18) 
]) 
 
def test_add(a,b,result): 
    assert a + b == result 