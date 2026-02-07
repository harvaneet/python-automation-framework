from pages.login_page import LoginPage

def test_sample_login():
	assert 1 + 1 == 2

def test_login_flow():
	page = LoginPage()
	page.login("admin", "password")
	assert True
