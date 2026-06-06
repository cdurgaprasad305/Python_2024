
import pytest

class TestClass:
    @pytest.fixture()   # decorator
    def setup(self):
        print("\n Launching browser...")
        print("Open application..")
        yield
        print("Closing browser...")
        print("Closing browser 2...")

    def test_Method1(self):
        print("This is test method1")
        assert True
    def test_Method2(self,setup):
        print("This is test method2")
        assert True


def test_my_benchmark(benchmark):
    # Code to benchmark
    result = benchmark(lambda: sum(range(1000)))
    assert result == 499500

