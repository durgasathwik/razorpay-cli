"""Tests for parse_json — guards against the regression where command modules
called parse_json(value) as a plain helper while it was strictly a Click callback
expecting (ctx, param, value)."""
import pytest
import click

from razorpay_cli.utils import parse_json


def test_plain_helper_form_with_json_string():
    assert parse_json('{"count": 10}') == {"count": 10}


def test_plain_helper_form_with_empty_string():
    assert parse_json("") == {}


def test_plain_helper_form_with_none():
    assert parse_json(None) == {}


def test_plain_helper_form_passes_dict_through():
    assert parse_json({"already": "dict"}) == {"already": "dict"}


def test_click_callback_form():
    # Click will invoke as callback(ctx, param, value)
    assert parse_json(None, None, '{"count": 5}') == {"count": 5}


def test_click_callback_form_with_empty():
    assert parse_json(None, None, None) == {}


def test_invalid_json_raises_bad_parameter():
    with pytest.raises(click.BadParameter):
        parse_json("{not valid json}")


def test_signature_rejects_unexpected_arity():
    with pytest.raises(TypeError):
        parse_json("a", "b")  # 2 args is neither form
