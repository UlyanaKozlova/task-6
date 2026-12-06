import base64
import math
from unittest.mock import Mock, patch

import pytest
import requests

from ru.hse.OperationException import OperationException
from ru.hse.OperationResponse import OperationResponse
from ru.hse.client.AccountManager import AccountManager
from ru.hse.client.ApiClient import ApiClient, REQUEST_TIMEOUT_SECONDS
from ru.hse.client.Client import Client


@pytest.mark.parametrize(
    ("method", "arguments", "path", "data"),
    [
        (
            "register",
            ("user", "secret"),
            "/register",
            {"login": "user", "password": "secret"},
        ),
        (
            "login",
            ("user", "secret"),
            "/login",
            {"login": "user", "password": "secret"},
        ),
        ("logout", ("user", 7), "/account/logout", {"login": "user", "session": 7}),
        (
            "get_balance",
            ("user", 7),
            "/account/balance",
            {"login": "user", "session": 7},
        ),
        (
            "deposit",
            ("user", 7, 5.0),
            "/account/deposit",
            {"login": "user", "session": 7, "amount": 5.0},
        ),
        (
            "withdraw",
            ("user", 7, 5.0),
            "/account/withdraw",
            {"login": "user", "session": 7, "amount": 5.0},
        ),
    ],
)
def test_http_operations_send_expected_request(method, arguments, path, data):
    client = ApiClient("https://example.test")
    response = Mock(text="0")

    with patch("ru.hse.client.ApiClient.requests.post", return_value=response) as post:
        result = getattr(client, method)(*arguments)

    assert result.code == OperationResponse.SUCCEED
    post.assert_called_once_with(
        f"https://example.test{path}",
        json=data,
        headers={"Content-Type": "application/json"},
        timeout=REQUEST_TIMEOUT_SECONDS,
    )


def test_http_timeout_is_reported_as_connection_error():
    client = ApiClient("https://example.test")

    with patch("ru.hse.client.ApiClient.requests.post", side_effect=requests.Timeout):
        result = client.withdraw("user", 7, 5.0)

    assert result.code == OperationResponse.CONNECTION_ERROR


def test_ping_passes_resolved_address_as_argument():
    client = ApiClient("https://example.test")
    address_info = [(0, 0, 0, "", ("127.0.0.1", 0))]
    with (
        patch("ru.hse.client.ApiClient.shutil.which", return_value="/usr/bin/ping"),
        patch("ru.hse.client.ApiClient.socket.getaddrinfo", return_value=address_info),
        patch("ru.hse.client.ApiClient.subprocess.Popen") as popen,
    ):
        popen.return_value.wait.return_value = 0
        assert client.ping("host; unwanted-command", 1)

    assert popen.call_args.args[0] == ["/usr/bin/ping", "-c", "1", "127.0.0.1"]
    assert not popen.call_args.kwargs.get("shell", False)


def test_ping_retries_after_an_unsuccessful_probe():
    client = ApiClient("https://example.test")
    with patch.object(client, "ping_server") as ping_server:
        ping_server.return_value.wait.side_effect = [1, 0]
        assert client.ping("host.example", 2)

    assert ping_server.call_count == 2


def test_response_handles_nested_payload_and_string_conversion():
    response = OperationResponse.from_string("4|3|0|1|text|with|separators")

    assert response.code == OperationResponse.INCORRECT_RESPONSE
    assert response.body.code == OperationResponse.SUCCEED
    assert response.body.body == "text|with|separators"
    assert (
        str(OperationResponse(OperationResponse.SUCCEED, "value")) == "SUCCEED[value]"
    )


def test_response_rejects_malformed_serialized_payload():
    response = OperationResponse.from_string("0|2|not-valid-base64")

    assert response.code == OperationResponse.UNDEFINED_ERROR
    assert response.body == "2|not-valid-base64"


@pytest.mark.parametrize(
    "body",
    [
        0,
        7,
        -1,
        2**63 - 1,
        -(2**63),
        2**63,
        -(2**63) - 1,
        10**100,
        -(10**100),
        3.5,
        -0.0,
        True,
        False,
    ],
)
def test_response_round_trips_numeric_body(body):
    encoded = OperationResponse(OperationResponse.SUCCEED, body).to_result_string()

    decoded = OperationResponse.from_string(encoded)

    assert decoded.code == OperationResponse.SUCCEED
    assert type(decoded.body) is type(body)
    assert decoded.body == body
    if isinstance(body, float) and body == 0:
        assert math.copysign(1, decoded.body) == math.copysign(1, body)


@pytest.mark.parametrize("body", [float("inf"), float("-inf"), float("nan")])
def test_response_round_trips_special_floats(body):
    encoded = OperationResponse(OperationResponse.SUCCEED, body).to_result_string()

    decoded = OperationResponse.from_string(encoded)

    assert decoded.code == OperationResponse.SUCCEED
    if math.isnan(body):
        assert math.isnan(decoded.body)
    else:
        assert decoded.body == body


# These are protocol-4 numeric pickle outputs from the previous client.
@pytest.mark.parametrize(
    ("payload", "expected"),
    [
        ("gARLBy4=", 7),
        ("gASVBgAAAAAAAABK/////y4=", -1),
        ("gASVCgAAAAAAAABHQAwAAAAAAAAu", 3.5),
        ("gASVDAAAAAAAAACKCQAAAAAAAACAAC4=", 2**63),
        ("gASILg==", True),
        ("gASJLg==", False),
    ],
)
def test_response_accepts_legacy_numeric_payload(payload, expected):
    decoded = OperationResponse.from_string(f"0|2|{payload}")

    assert decoded.code == OperationResponse.SUCCEED
    assert type(decoded.body) is type(expected)
    assert decoded.body == expected


def test_legacy_payload_cannot_execute_pickle_operations():
    payload = base64.b64encode(b"\x80\x04cos\nsystem\n\x8c\x06whoami\x85R.")

    with patch("os.system") as system:
        decoded = OperationResponse.from_string(f"0|2|{payload.decode('ascii')}")

    assert decoded.code == OperationResponse.UNDEFINED_ERROR
    system.assert_not_called()


def test_legacy_numeric_payload_with_invalid_frame_is_rejected():
    payload = bytearray(base64.b64decode("gASVCgAAAAAAAABHQAwAAAAAAAAu"))
    payload[3] += 1
    encoded = base64.b64encode(payload).decode("ascii")

    decoded = OperationResponse.from_string(f"0|2|{encoded}")

    assert decoded.code == OperationResponse.UNDEFINED_ERROR


def test_zero_session_can_register_and_log_out():
    auth_source = Mock()
    auth_source.register.return_value = OperationResponse(OperationResponse.SUCCEED, 0)
    auth_source.logout.return_value = OperationResponse(OperationResponse.SUCCEED)
    manager = AccountManager(auth_source, Mock())

    account = manager.register("user", "secret")

    assert account is not None
    assert account.active_session == 0
    assert manager.logout(account)
    auth_source.logout.assert_called_once_with("user", 0)


@pytest.mark.parametrize("method", ["call_register", "call_login"])
@pytest.mark.parametrize("session", [False, True])
def test_boolean_session_is_rejected(method, session):
    auth_source = Mock()
    response = OperationResponse(OperationResponse.SUCCEED, session)
    auth_source.register.return_value = response
    auth_source.login.return_value = response
    manager = AccountManager(auth_source, Mock())

    result = getattr(manager, method)("user", "secret")

    assert result.code == OperationResponse.INCORRECT_RESPONSE
    assert result.body is response


@pytest.mark.parametrize(
    "error_code",
    [OperationResponse.ALREADY_INITIATED, OperationResponse.ALREADY_LOGGED],
)
def test_duplicate_registration_preserves_error_code(error_code):
    auth_source = Mock()
    auth_source.register.return_value = OperationResponse(error_code)
    client = Client(auth_source, Mock())

    with pytest.raises(OperationException) as exc_info:
        client.register("user", "secret")

    assert exc_info.value.response.code == error_code
