"""Step definitions for @prototype scenarios in openspec/netwatch.feature."""
from __future__ import annotations

import pytest
from pytest_bdd import given, parsers, scenarios, then, when

scenarios("../../openspec/netwatch.feature")

_VALID_PEER_STATUSES = {"active", "stale", "disconnected"}


@given("the watcher is running with sim data")
def watcher_sim(client):
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json().get("mode") == "prototype-sim"


@given("the watcher is running")
def watcher_running(client):
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json().get("status") == "ok"


@given(parsers.parse('an IP {ip} is selected'))
def ip_selected(ip: str, context):
    context["selected_ip"] = ip


@when("I open the Activity panel")
def open_activity(services_payload):
    assert "services" in services_payload


@when("I look at Connection history for the last 1h")
def connection_history(netflow_payload, context):
    context["netflow"] = netflow_payload


@when(parsers.parse('I choose "Block IP" and Accept'))
def block_ip_accept(context, block_response):
    ip = context["selected_ip"]
    block_response["post"](ip, "ip")


@when(parsers.parse('I choose "Block network"'))
def block_network(context, block_response):
    ip = context["selected_ip"]
    block_response["post"](ip, "network")


@then(
    parsers.parse(
        'I see services "{a}", "{b}", and "{c}"'
    )
)
def see_services(a: str, b: str, c: str, services_payload):
    names = {svc["name"] for svc in services_payload["services"]}
    for expected in (a, b, c):
        assert expected in names


@then("each service shows peers with status active, stale, or disconnected")
def peer_statuses(services_payload):
    for svc in services_payload["services"]:
        for peer in svc["peers"]:
            assert peer["status"] in _VALID_PEER_STATUSES


@then("each service has a VirusTotal-style badge")
def vt_badges(services_payload):
    for svc in services_payload["services"]:
        assert svc.get("badge") == "VirusTotal"


@then(
    "I see entries with protocol, remote IP:port, relative time, and byte size"
)
def netflow_entries(context):
    windows = context["netflow"]["windows"]
    assert windows
    for window in windows:
        for flow in window["flows"]:
            assert flow.get("proto")
            assert flow.get("remote")
            assert flow.get("ago")
            assert flow.get("size")


@then('the view is labeled "netflow"')
def netflow_labeled(context):
    note = context["netflow"].get("note", "")
    assert "netflow" in note.lower()


@then(
    parsers.parse(
        'the generated nft rule is "{rule}"'
    )
)
def rule_equals(rule: str, block_response):
    assert block_response["body"]["rule"] == rule


@then(parsers.parse("the generated nft rule covers {cidr}"))
def rule_covers(cidr: str, block_response):
    body = block_response["body"]
    assert cidr in body["rule"]
    assert body["mode"] == "network"
    assert body["applied"] is False


@pytest.fixture
def context():
    return {}