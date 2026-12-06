import shutil
import socket

# ping is executed without a shell and with a resolved address as an argument.
import subprocess  # nosec B404

import requests

from ru.hse.IAccountDataSource import IAccountDataSource
from ru.hse.IAuthorizationSource import IAuthorizationSource
from ru.hse.OperationResponse import OperationResponse

REQUEST_TIMEOUT_SECONDS = 10


class ApiClient(IAccountDataSource, IAuthorizationSource):
    def __init__(self, url: str):
        self.connection_uri = url

    def _post(self, path: str, data: dict) -> OperationResponse:
        try:
            response = requests.post(
                f"{self.connection_uri}{path}",
                json=data,
                headers={"Content-Type": "application/json"},
                timeout=REQUEST_TIMEOUT_SECONDS,
            )
            response.raise_for_status()
            return OperationResponse.from_string(response.text)
        except (requests.ConnectionError, requests.Timeout) as exc:
            return OperationResponse(OperationResponse.CONNECTION_ERROR, str(exc))
        except Exception as exc:
            return OperationResponse(OperationResponse.UNDEFINED_ERROR, str(exc))

    def withdraw(self, login: str, session: int, balance: float) -> OperationResponse:
        return self._post(
            "/account/withdraw", {"login": login, "session": session, "amount": balance}
        )

    def deposit(self, login: str, session: int, amount: float) -> OperationResponse:
        return self._post(
            "/account/deposit", {"login": login, "session": session, "amount": amount}
        )

    def get_balance(self, login: str, session: int) -> OperationResponse:
        return self._post("/account/balance", {"login": login, "session": session})

    def register(self, login: str, password: str) -> OperationResponse:
        return self._post("/register", {"login": login, "password": password})

    def login(self, login: str, password: str) -> OperationResponse:
        return self._post("/login", {"login": login, "password": password})

    def logout(self, login: str, active_session: int) -> OperationResponse:
        return self._post(
            "/account/logout", {"login": login, "session": active_session}
        )

    def ping_server(self, host: str) -> subprocess.Popen[bytes]:
        ping_path = shutil.which("ping")
        if ping_path is None:
            raise FileNotFoundError("ping executable was not found")
        address = str(socket.getaddrinfo(host, None, type=socket.SOCK_DGRAM)[0][4][0])
        # The executable comes from PATH; the host is a resolved IP address.
        return subprocess.Popen([ping_path, "-c", "1", address])  # nosec B603

    def ping(self, host: str, retry_count: int) -> bool:
        for _ in range(max(1, retry_count)):
            try:
                process = self.ping_server(host)
            except OSError:
                return False
            try:
                if process.wait(timeout=REQUEST_TIMEOUT_SECONDS) == 0:
                    return True
            except subprocess.TimeoutExpired:
                process.kill()
                process.wait()
        return False
