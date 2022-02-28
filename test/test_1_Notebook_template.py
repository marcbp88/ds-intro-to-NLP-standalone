from testbook import testbook

@testbook('1_Notebook_template.ipynb', execute=True)
def test_func_sum_10(tb):
    func_sum = tb.ref('func_sum')
    assert func_sum(5,5) == 10

@testbook('1_Notebook_template.ipynb', execute=True)
def test_func_sum_any(tb):
    func_sum = tb.ref('func_sum')
    assert func_sum(3,5) == 8

@testbook('1_Notebook_template.ipynb', execute=True)
def test_func_f(tb):
    func_f = tb.ref('func_f')
    assert func_f(2) == 5