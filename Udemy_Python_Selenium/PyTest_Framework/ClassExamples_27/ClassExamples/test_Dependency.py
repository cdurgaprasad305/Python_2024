import pytest
class TestClass:

    @pytest.mark.dependency()
    def test_openApp(self):
        print("Opening the application...")
        assert True

    @pytest.mark.dependency(depends=['TestClass::test_openApp'])
    def test_login(self):
        print("Logging in to the application...")
        assert True

    @pytest.mark.dependency(depends=['TestClass::test_login'])
    def test_search(self):
        print("Searching for an item...")
        assert False

    @pytest.mark.dependency(depends=['TestClass::test_login','TestClass::test_search'])
    def test_advsearch(self):
        print("Performing advanced search...")
        assert True

    @pytest.mark.dependency(depends=['TestClass::test_login'])
    def test_logout(self):
        print("Logging out of the application...")
        assert True

    # Note if we are not provide the assert with (True/False), it will consider as method/function is pass
    # and will not execute the dependent test cases.

    # If we prove the assert with False, it will consider as method/function is fail


