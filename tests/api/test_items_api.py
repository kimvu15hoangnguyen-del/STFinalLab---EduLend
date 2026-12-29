import pytest

from api.schemas import ITEM, ITEMS, check


@pytest.mark.smoke
@pytest.mark.req("REQ-02")
def test_positive_list_all_items(guest):
    body = check(guest.items(), 200, ITEMS)
    assert body["total"] == len(body["items"]) == 7


@pytest.mark.req("REQ-02")
@pytest.mark.parametrize("q", ["laptop", "  LAPTOP ", "Laptop Dell"])
def test_positive_search_ignores_case_and_spaces(guest, q):
    body = check(guest.items(q=q), 200, ITEMS)
    assert [i["name"] for i in body["items"]] == ["Laptop Dell"]


@pytest.mark.req("REQ-02")
def test_positive_filters_combined(guest):
    body = check(guest.items(category="AUDIO", available="1", q="o"), 200, ITEMS)
    assert [i["id"] for i in body["items"]] == [5, 6]


@pytest.mark.req("REQ-02")
def test_negative_unknown_category_422(guest):
    assert "category" in check(guest.items(category="PIZZA"), 422)["fields"]


@pytest.mark.req("REQ-03")
def test_positive_item_detail(guest):
    body = check(guest.item(1), 200, ITEM)
    assert (body["name"], body["available"]) == ("Laptop Dell", 5)


@pytest.mark.req("REQ-03")
def test_negative_item_not_found(guest):
    check(guest.item(999), 404)


@pytest.mark.req("REQ-12")
@pytest.mark.parametrize("value", ["abc", "true", "1.5"])
def test_negative_bad_available_param_is_4xx(guest, value):
    res = guest.items(available=value)
    check(res, 422)
    assert "Traceback" not in res.text


@pytest.mark.req("REQ-12")
def test_negative_very_long_id_is_4xx(guest):
    check(guest.item("9" * 5000), 404)


@pytest.mark.req("REQ-12")
def test_negative_options_method_is_json_4xx(guest):
    check(guest.call("OPTIONS", "/api/items"), 405)


@pytest.mark.req("REQ-12")
def test_negative_unknown_path_is_json_404(guest):
    check(guest.call("GET", "/api/khong-co"), 404)
