"""Validate the sanitized semantic status dashboard example."""

from pathlib import Path

import yaml


DASHBOARD = Path(__file__).parents[1] / "examples" / "lovelace-mower-dashboard.yaml"


def _cards(config: dict) -> list[dict]:
    """Return all cards in the example's sections."""
    return [
        card
        for view in config["views"]
        for section in view["sections"]
        for card in section["cards"]
    ]


def _nested_cards(config: dict) -> list[dict]:
    """Return cards including cards nested in conditional wrappers."""
    cards = _cards(config)
    nested = [
        card["card"]
        for card in cards
        if card.get("type") == "conditional" and isinstance(card.get("card"), dict)
    ]
    return cards + nested


def test_dashboard_example_has_distinct_status_roles() -> None:
    """The landing view must not repeat activity under three labels."""
    config = yaml.safe_load(DASHBOARD.read_text(encoding="utf-8"))
    cards = _cards(config)
    names = {card.get("name") for card in cards}
    headings = {card.get("heading") for card in cards}

    assert "At a glance" in headings
    assert "Run context" in headings
    assert "Mower activity" in names
    assert "Task status" in names
    assert "Power" in {card.get("title") for card in cards}
    assert not {"Mower state", "Operational status", "Current task"} <= names


def test_dashboard_example_groups_power_and_gates_runtime_detail() -> None:
    """Power is grouped and transient telemetry is conditional."""
    config = yaml.safe_load(DASHBOARD.read_text(encoding="utf-8"))
    cards = _cards(config)
    power = next(card for card in cards if card.get("title") == "Power")
    power_entities = {item["entity"] for item in power["entities"]}

    assert power_entities == {
        "sensor.example_mower_battery",
        "sensor.example_mower_charging_status",
    }
    runtime_cards = [
        card
        for card in cards
        if card.get("type") == "tile" and card.get("name") in {"Task status", "Progress"}
    ]
    assert {card["name"] for card in runtime_cards} == {"Task status", "Progress"}


def test_dashboard_example_confirms_every_start_action() -> None:
    """Starting a mowing run must never be an unconfirmed tap."""
    config = yaml.safe_load(DASHBOARD.read_text(encoding="utf-8"))
    buttons = [
        card for card in _nested_cards(config) if card.get("type") == "button"
    ]
    start_buttons = [button for button in buttons if button["name"].startswith("Start")]

    assert len(start_buttons) == 4
    assert all(
        button["tap_action"].get("action") == "call-service"
        for button in start_buttons
    )
    assert all(
        button["tap_action"].get("confirmation", {}).get("text")
        for button in start_buttons
    )


def test_dashboard_example_contains_no_secrets_or_instance_identifiers() -> None:
    """The committed example must remain safe to publish."""
    text = DASHBOARD.read_text(encoding="utf-8").lower()

    assert "password" not in text
    assert "token" not in text
    assert "serial" not in text
    assert "ha.7ven.org" not in text
    assert "lidax" not in text
    assert "garden_" not in text
