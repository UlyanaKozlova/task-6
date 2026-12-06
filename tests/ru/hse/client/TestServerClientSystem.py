import os
import shutil
import time
import socket
import pytest
import requests

# The test starts the bundled server with a fixed argument list and no shell.
from subprocess import Popen, PIPE, TimeoutExpired, run  # nosec B404
from pathlib import Path
from uuid import uuid4
from unittest.mock import Mock

from ru.hse.OperationException import OperationException
from ru.hse.OperationResponse import OperationResponse
from ru.hse.client.Client import Client


def _wait_for_server(host: str, port: int, timeout_s: float = 10.0) -> None:
    deadline = time.monotonic() + timeout_s
    while time.monotonic() < deadline:
        try:
            response = requests.post(
                f"http://{host}:{port}/account/balance",
                json={"login": "", "session": 0},
                timeout=0.3,
            )
        except (requests.ConnectionError, requests.Timeout):
            response = None
        if (
            response is not None
            and response.status_code == 200
            and OperationResponse.from_string(response.text).code
            == OperationResponse.NOT_LOGGED
        ):
            return
        time.sleep(0.1)
    raise RuntimeError(
        f"Server did not become ready on {host}:{port} within {timeout_s}s"
    )


def test_wait_for_server_retries_until_route_is_ready(monkeypatch):
    post = Mock(
        side_effect=[
            requests.ConnectionError("starting"),
            Mock(status_code=404),
            Mock(status_code=200, text="2"),
        ]
    )
    monkeypatch.setattr(requests, "post", post)

    _wait_for_server("127.0.0.1", 7000, timeout_s=1)

    assert post.call_count == 3


class TestServerClientSystem:
    @pytest.fixture(scope="module", autouse=True)
    def server_for_tests(self, tmp_path_factory):
        server_url = os.getenv("SERVER_URL")
        if server_url:
            yield server_url
            return

        project_root = Path(__file__).resolve().parents[4]
        server_dir = project_root / "server"
        jar_path = server_dir / "HomeTask04Java.jar"
        storage_dir = tmp_path_factory.mktemp("server-data")
        java_path = shutil.which("java")
        if java_path is None:
            raise RuntimeError("Java is required for the system tests")
        with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as listener:
            listener.bind(("127.0.0.1", 0))
            port = listener.getsockname()[1]

        process = Popen(  # nosec B603
            [java_path, "-jar", str(jar_path), str(port)],
            cwd=str(storage_dir),
            stdin=PIPE,
            stdout=PIPE,
            stderr=PIPE,
            text=True,
        )

        try:
            _wait_for_server("127.0.0.1", port, timeout_s=12)
            yield f"http://127.0.0.1:{port}"
        finally:
            if process.poll() is None:
                try:
                    if process.stdin:
                        process.stdin.write("stop\n")
                        process.stdin.flush()
                    process.wait(timeout=5)
                except (BrokenPipeError, OSError, TimeoutExpired):
                    process.terminate()
                    try:
                        process.wait(timeout=3)
                    except TimeoutExpired:
                        process.kill()
                        process.wait()

    @pytest.fixture(autouse=True)
    def setup_client(self, server_for_tests):
        self.client = Client(server_for_tests, None)

    def test_client_register_success(self):
        # arrange
        login = f"register_{uuid4().hex}"

        # act
        account = self.client.register(login, "somePassword")

        # assert
        assert account is not None
        assert account.active_session is not None

        self.client.logout(account)

    def test_client_login_success(self):
        # arrange
        login = f"relogin_{uuid4().hex}"
        account = self.client.register(login, "somePassword")
        self.client.logout(account)

        # act
        account = self.client.login(login, "somePassword")

        # assert
        assert account is not None
        assert account.active_session is not None

        self.client.logout(account)

    def test_client_balance_and_transfers(self):
        login = f"transfer_{uuid4().hex}"
        account = self.client.register(login, "somePassword")

        assert self.client.get_balance(account) == 0.0
        assert self.client.deposit(account, 25.0) == 25.0
        assert self.client.withdraw(account, 5.0) == 20.0
        assert self.client.get_balance(account) == 20.0

        self.client.logout(account)

    def test_server_rejects_duplicate_registration(self):
        login = f"duplicate_{uuid4().hex}"
        account = self.client.register(login, "somePassword")
        self.client.logout(account)

        with pytest.raises(OperationException) as exc_info:
            self.client.register(login, "somePassword")

        assert exc_info.value.response.code == OperationResponse.ALREADY_LOGGED

    def test_numeric_response_interoperates_with_java(self, tmp_path):
        java_source = """
import java.math.BigInteger;
import ru.hse.OperationResponse;

public class ResponseWireProbe {
    public static void main(String[] args) {
        for (String encoded : args) {
            OperationResponse response = OperationResponse.fromString(encoded);
            Object body = response.body;
            System.out.println("PYTHON:" + response.code + ":" +
                (body == null ? "null" : body.getClass().getName()) + ":" + body);
        }
        Object[] values = {0L, 7L, -1L, Long.MAX_VALUE, Long.MIN_VALUE,
            new BigInteger("9223372036854775808"),
            new BigInteger("-9223372036854775809"),
            BigInteger.TEN.pow(100), BigInteger.TEN.pow(100).negate(),
            3.5, -0.0, true, false,
            BigInteger.ZERO, BigInteger.ONE, BigInteger.ONE.negate(),
            Integer.valueOf(7), Short.valueOf((short) 7), Byte.valueOf((byte) 7),
            Float.valueOf(3.5f)};
        for (Object value : values) {
            System.out.println("JAVA:" + new OperationResponse(0, value).toResultString());
        }
    }
}
"""
        java_file = tmp_path / "ResponseWireProbe.java"
        java_file.write_text(java_source)
        jar_path = Path(__file__).resolve().parents[4] / "server/HomeTask04Java.jar"
        java_path = shutil.which("java")
        if java_path is None:
            raise RuntimeError("Java is required for the system tests")
        bodies = [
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
        ]
        encoded = [
            OperationResponse(OperationResponse.SUCCEED, body).to_result_string()
            for body in bodies
        ]
        # The command launches the bundled Java class without a shell.
        result = run(  # nosec B603
            [java_path, "-cp", str(jar_path), str(java_file), *encoded],
            capture_output=True,
            check=True,
            text=True,
            timeout=30,
        )

        lines = result.stdout.splitlines()
        expected_classes = (
            ["java.lang.Long"] * 5
            + ["java.math.BigInteger"] * 4
            + ["java.lang.Double"] * 2
            + ["java.lang.Boolean"] * 2
        )
        for line, body, java_class in zip(
            lines[: len(bodies)], bodies, expected_classes
        ):
            expected_value = str(body).lower() if isinstance(body, bool) else str(body)
            assert line == f"PYTHON:0:{java_class}:{expected_value}"
        java_lines = lines[len(bodies) :]
        java_bodies = bodies + [0, 1, -1, 7, 7, 7, 3.5]
        assert len(java_lines) == len(java_bodies)
        for line, body in zip(java_lines, java_bodies):
            assert line.startswith("JAVA:")
            decoded = OperationResponse.from_string(line.removeprefix("JAVA:"))
            assert decoded.code == OperationResponse.SUCCEED
            assert type(decoded.body) is type(body)
            assert decoded.body == body
