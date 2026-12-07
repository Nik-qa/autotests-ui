import allure

@allure.step("Opening browser")
def open_browser():
    with allure.step("Get browser "):
        ...

    with allure.step("Start browser"):
        ...

@allure.step("Creating course with title '{title}'")
def create_course(title: str):
    ...


@allure.step("Closing browser")
def close_browser():
    ...

def test_feature():
    create_course(title="Locust")
    create_course(title="Pytest")
    create_course(title="Python")
    create_course(title="Playwright")

# def test_feature():
#     with allure.step('Opening browser'):
#         ...
#     with allure.step('Creating course'):
#         ...
#     with allure.step('Closing browser'):
#         ...