import dash
from dash import html
from app.index import app

def test_header_exists(dash_duo):
    dash_duo.start_server(app)
    assert dash_duo.find_element("#header").text == "Sales Report"

def test_visualization_exists(dash_duo):
    dash_duo.start_server(app)
    dash_duo.find_element("#sales_graph")

def test_region_picker_exists(dash_duo):
    dash_duo.start_server(app)
    dash_duo.find_element("#region_btns")
