from playwright.sync_api import Page, expect


def test_heading(page: Page):
    page.goto("http://localhost:5173/")
    expect(page.get_by_role("heading", name="potluck")).to_be_visible()



def test_button(page: Page):
    page.goto("http://localhost:5173/")
    expect(page.get_by_role("button", name="Load Meal")).to_be_visible()


def test_inputs(page: Page):
    page.goto("http://localhost:5173/")
    expect(page.get_by_role("textbox", name="Dish", exact=True)).to_be_visible()
    dish_textbox = page.get_by_role("textbox", name="Dish", exact=True)
    dish_textbox.fill("Pasta")


def test_servings_label(page: Page):
    page.goto('http://localhost:5173/')
    expect(page.get_by_role('spinbutton', name='Serves')).to_be_visible()


def test_load_meal_button(page: Page):
    page.goto('http://localhost:5173/')
    expect(page.get_by_role('button', name='Load Meal')).to_be_visible()


def test_name_input(page: Page):
    page.goto('http://localhost:5173/')
    name_input = page.get_by_role("textbox", name="Your name", exact=True).first
    expect(name_input).to_be_visible()
    name_input.fill("Eddy")