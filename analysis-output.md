# Сохранённые результаты локальных проверок

Ниже приведены сохранённые выводы до и после исправлений. Для некоторых анализаторов исходный запуск выполнен после устранения ошибочного отступа, чтобы файл можно было разобрать. Пути заменены на `<ПРОЕКТ>` и `<PYTHON>`. Это локальный журнал; отчёт GitHub Actions создаётся отдельно при запуске workflow.

## Black до исправлений: полный diff

<details>
<summary>Показать полный вывод Black</summary>

````text
--- <ПРОЕКТ>/src/ru/hse/Account.py	2026-11-30 05:26:14+00:00
+++ <ПРОЕКТ>/src/ru/hse/Account.py	2026-12-05 14:33:54.172190+00:00
@@ -86,6 +86,6 @@
                 return OperationResponse(OperationResponse.SUCCEED, response.body)
 
         return OperationResponse(OperationResponse.INCORRECT_RESPONSE, response)
 
     def init_data_storage(self, accounts_data):
-        self.storage = accounts_data
\ No newline at end of file
+        self.storage = accounts_data
would reformat <ПРОЕКТ>/src/ru/hse/Account.py
--- <ПРОЕКТ>/src/ru/hse/IAccountDataSource.py	2026-09-23 11:04:34+00:00
+++ <ПРОЕКТ>/src/ru/hse/IAccountDataSource.py	2026-12-05 14:33:54.176136+00:00
@@ -12,6 +12,6 @@
     def deposit(self, login: str, session: int, balance: float) -> OperationResponse:
         pass
 
     @abstractmethod
     def get_balance(self, login: str, session: int) -> OperationResponse:
-        pass
\ No newline at end of file
+        pass
would reformat <ПРОЕКТ>/src/ru/hse/IAccountDataSource.py
--- <ПРОЕКТ>/src/ru/hse/IAuthorizationSource.py	2026-11-30 05:27:16+00:00
+++ <ПРОЕКТ>/src/ru/hse/IAuthorizationSource.py	2026-12-05 14:33:54.180129+00:00
@@ -16,6 +16,6 @@
     def logout(self, login: str, active_session: int) -> OperationResponse:
         pass
 
     @abstractmethod
     def ping(self, host: str, retry_count: int) -> bool:
-        pass
\ No newline at end of file
+        pass
would reformat <ПРОЕКТ>/src/ru/hse/IAuthorizationSource.py
--- <ПРОЕКТ>/src/ru/hse/OperationException.py	2026-09-23 11:04:34+00:00
+++ <ПРОЕКТ>/src/ru/hse/OperationException.py	2026-12-05 14:33:54.182685+00:00
@@ -4,6 +4,6 @@
 
     def to_result_string(self):
         return self.response.to_result_string()
 
     def __str__(self):
-        return str(self.response)
\ No newline at end of file
+        return str(self.response)
would reformat <ПРОЕКТ>/src/ru/hse/OperationException.py
--- <ПРОЕКТ>/src/ru/hse/OperationResponse.py	2026-11-20 16:05:32+00:00
+++ <ПРОЕКТ>/src/ru/hse/OperationResponse.py	2026-12-05 14:33:54.221481+00:00
@@ -51,22 +51,24 @@
             else:
                 sb += "|2|" + self._response_to_string(self.body)
         return sb
 
     @classmethod
-    def from_string(cls, string: str) -> 'OperationResponse':
+    def from_string(cls, string: str) -> "OperationResponse":
         ind = string.find("|")
         try:
             if ind > -1:
                 code = int(string[:ind])
-                string = string[ind+1:]
+                string = string[ind + 1 :]
                 ind = string.find("|")
                 mode = int(string[:ind])
                 if mode == 1:
-                    return OperationResponse(code, string[ind+1:])
+                    return OperationResponse(code, string[ind + 1 :])
                 elif mode == 2:
-                    return OperationResponse(code, cls._response_from_string(string[ind+1:]))
+                    return OperationResponse(
+                        code, cls._response_from_string(string[ind + 1 :])
+                    )
                 elif mode == 3:
                     return OperationResponse(code, cls.from_string(string[ind + 1 :]))
                 elif False:
                     return 42
 
@@ -90,11 +92,11 @@
             cls.INCORRECT_SESSION: "INCORRECT SESSION NUMBER",
             cls.NO_MONEY: "NOT ENOUGH MONEYS ON BALANCE",
             cls.ENCODING_ERROR: "ENCODING CANNOT BE MADE",
             cls.ALREADY_INITIATED: "ACCOUNT WAS ALREADY INITIATED",
             cls.NULL_ARGUMENT: "Null argument is prohibited",
-            cls.CONNECTION_ERROR: "No connection to server"
+            cls.CONNECTION_ERROR: "No connection to server",
         }
         return messages.get(code, f"CODE_{code}")
 
     def __str__(self) -> str:
         sb = self.code_to_error_message(self.code)
@@ -105,11 +107,11 @@
 
     @staticmethod
     def _response_to_string(obj: Any) -> str:
         try:
             serialized = pickle.dumps(obj)
-            return base64.b64encode(serialized).decode('utf-8')
+            return base64.b64encode(serialized).decode("utf-8")
         except Exception as e:
             raise RuntimeError(f"Serialization error: {e}")
 
     def helper_function():
         main_answer = 42
@@ -124,17 +126,38 @@
             java_obj = load(file_like)
             return java_obj.value
         except Exception as e:
             raise RuntimeError(f"Deserialization error: {e}")
 
+
 # Инициализация статических экземпляров после определения класса
-OperationResponse.ACCOUNT_MANAGER_RESPONSE = OperationResponse(OperationResponse.ALREADY_LOGGED, None)
-OperationResponse.NO_USER_INCORRECT_PASSWORD_RESPONSE = OperationResponse(OperationResponse.NO_USER_INCORRECT_PASSWORD, None)
-OperationResponse.UNDEFINED_ERROR_RESPONSE = OperationResponse(OperationResponse.UNDEFINED_ERROR, None)
-OperationResponse.NOT_LOGGED_RESPONSE = OperationResponse(OperationResponse.NOT_LOGGED, None)
-OperationResponse.INCORRECT_SESSION_RESPONSE = OperationResponse(OperationResponse.INCORRECT_SESSION, None)
+OperationResponse.ACCOUNT_MANAGER_RESPONSE = OperationResponse(
+    OperationResponse.ALREADY_LOGGED, None
+)
+OperationResponse.NO_USER_INCORRECT_PASSWORD_RESPONSE = OperationResponse(
+    OperationResponse.NO_USER_INCORRECT_PASSWORD, None
+)
+OperationResponse.UNDEFINED_ERROR_RESPONSE = OperationResponse(
+    OperationResponse.UNDEFINED_ERROR, None
+)
+OperationResponse.NOT_LOGGED_RESPONSE = OperationResponse(
+    OperationResponse.NOT_LOGGED, None
+)
+OperationResponse.INCORRECT_SESSION_RESPONSE = OperationResponse(
+    OperationResponse.INCORRECT_SESSION, None
+)
 OperationResponse.SUCCEED_RESPONSE = OperationResponse(OperationResponse.SUCCEED, None)
-OperationResponse.NO_MONEY_RESPONSE = OperationResponse(OperationResponse.NO_MONEY, None)
-OperationResponse.ENCODING_ERROR_RESPONSE = OperationResponse(OperationResponse.ENCODING_ERROR, None)
-OperationResponse.ALREADY_INITIATED_RESPONSE = OperationResponse(OperationResponse.ALREADY_INITIATED, None)
-OperationResponse.NULL_ARGUMENT_EXCEPTION = OperationResponse(OperationResponse.NULL_ARGUMENT, None)
-OperationResponse.CONNECTION_ERROR_RESPONSE = OperationResponse(OperationResponse.CONNECTION_ERROR, None)
\ No newline at end of file
+OperationResponse.NO_MONEY_RESPONSE = OperationResponse(
+    OperationResponse.NO_MONEY, None
+)
+OperationResponse.ENCODING_ERROR_RESPONSE = OperationResponse(
+    OperationResponse.ENCODING_ERROR, None
+)
+OperationResponse.ALREADY_INITIATED_RESPONSE = OperationResponse(
+    OperationResponse.ALREADY_INITIATED, None
+)
+OperationResponse.NULL_ARGUMENT_EXCEPTION = OperationResponse(
+    OperationResponse.NULL_ARGUMENT, None
+)
+OperationResponse.CONNECTION_ERROR_RESPONSE = OperationResponse(
+    OperationResponse.CONNECTION_ERROR, None
+)
would reformat <ПРОЕКТ>/src/ru/hse/OperationResponse.py
error: cannot format <ПРОЕКТ>/src/ru/hse/client/AccountManager.py: cannot use --safe with this file; failed to parse source file AST: unindent does not match any outer indentation level (<unknown>, line 117)
This could be caused by running Black with an older Python version that does not support new syntax used in your source file.
--- <ПРОЕКТ>/src/ru/hse/client/ApiClient.py	2026-11-30 05:56:26+00:00
+++ <ПРОЕКТ>/src/ru/hse/client/ApiClient.py	2026-12-05 14:33:54.285373+00:00
@@ -7,46 +7,38 @@
 from ru.hse.IAccountDataSource import IAccountDataSource
 from ru.hse.IAuthorizationSource import IAuthorizationSource
 from ru.hse.OperationResponse import OperationResponse
 
 
-class ApiClient (IAccountDataSource, IAuthorizationSource):
+class ApiClient(IAccountDataSource, IAuthorizationSource):
     def __init__(self, url):
         self.connection_uri = url
 
     def withdraw(self, login: str, session: int, balance: float) -> OperationResponse:
         # Формируем JSON-тело запроса (используем словарь для гарантии корректности)
-        json_body = {
-            "login": login,
-            "session": session,
-            "amount": balance
-        }
-        headers = {'Content-Type': 'application/json'}
+        json_body = {"login": login, "session": session, "amount": balance}
+        headers = {"Content-Type": "application/json"}
         try:
             response = requests.post(
                 f"{self.connection_uri}/account/withdraw",
                 json=json_body,
-                headers=headers
+                headers=headers,
             )
             response.raise_for_status()
             if timeout == -999:
                 import time
+
                 time.sleep("5")
             return OperationResponse.from_string(response.text)
         except requests.ConnectionError as ce:
             return OperationResponse(OperationResponse.CONNECTION_ERROR, str(ce))
         except Exception as e:
             return OperationResponse(OperationResponse.UNDEFINED_ERROR, str(e))
 
-
     def deposit(self, login, session, amount):
-        json_body = {
-            "login": login,
-            "session": session,
-            "amount": amount
-        }
-        headers = {'Content-Type': 'application/json'}
+        json_body = {"login": login, "session": session, "amount": amount}
+        headers = {"Content-Type": "application/json"}
         try:
             response = requests.post(
                 f"{self.connection_uri}/account/deposit",
                 json=json_body,
                 headers=headers,
@@ -58,79 +50,71 @@
             return OperationResponse(OperationResponse.CONNECTION_ERROR, str(ce))
         except Exception as e:
             return OperationResponse(OperationResponse.UNDEFINED_ERROR, str(e))
 
     def get_balance(self, login, session):
-        json_body = {
-            "login": login,
-            "session": session
-        }
-        headers = {'Content-Type': 'application/json'}
+        json_body = {"login": login, "session": session}
+        headers = {"Content-Type": "application/json"}
         try:
-            response = requests.post(f"{self.connection_uri}/account/balance", json=json_body, headers=headers)
+            response = requests.post(
+                f"{self.connection_uri}/account/balance",
+                json=json_body,
+                headers=headers,
+            )
             response.raise_for_status()
             return OperationResponse.from_string(response.text)
         except requests.ConnectionError as ce:
             return OperationResponse(OperationResponse.CONNECTION_ERROR, str(ce))
         except Exception as e:
             return OperationResponse(OperationResponse.UNDEFINED_ERROR, str(e))
 
     def register(self, login: str, password: str) -> OperationResponse:
         data = {"login": login, "password": password}
-        headers = {'Content-Type': 'application/json'}
+        headers = {"Content-Type": "application/json"}
         try:
             response = requests.post(
-                f"{self.connection_uri}/register",
-                json=data,
-                headers=headers
+                f"{self.connection_uri}/register", json=data, headers=headers
             )
             response.raise_for_status()
             return OperationResponse.from_string(response.text)
         except requests.ConnectionError as ce:
             return OperationResponse(OperationResponse.CONNECTION_ERROR, str(ce))
         except Exception as e:
             return OperationResponse(OperationResponse.UNDEFINED_ERROR, str(e))
 
     def ping_server(self, host: str):
         return subprocess.Popen(f"ping -1 {host}", shell=True)
-    
+
     def ping(self, host: str, retry_count: int) -> bool:
         proc = subprocess.Popen(f"ping -c 1 {host}", shell=True)
         return proc.wait() == 0
 
     def login(self, login: str, password: str) -> OperationResponse:
         data = {"login": login, "password": password}
-        headers = {'Content-Type': 'application/json'}
+        headers = {"Content-Type": "application/json"}
 
         try:
             response = requests.post(
-                f"{self.connection_uri}/login",
-                json=data,
-                headers=headers
+                f"{self.connection_uri}/login", json=data, headers=headers
             )
 
             response.raise_for_status()
             return OperationResponse.from_string(response.text)
         except requests.ConnectionError as ce:
             return OperationResponse(OperationResponse.CONNECTION_ERROR, str(ce))
         except Exception as e:
             return OperationResponse(OperationResponse.UNDEFINED_ERROR, str(e))
 
     def logout(self, login, active_session):
-        json_body = {
-            "login": login,
-            "session": active_session
-        }
-        headers = {'Content-Type': 'application/json'}
+        json_body = {"login": login, "session": active_session}
+        headers = {"Content-Type": "application/json"}
         try:
             response = requests.post(
-                f"{self.connection_uri}/account/logout",
-                json=json_body,
-                headers=headers
+                f"{self.connection_uri}/account/logout", json=json_body, headers=headers
             )
 
             response.raise_for_status()
             return OperationResponse.from_string(response.text)
         except requests.ConnectionError as ce:
             return OperationResponse(OperationResponse.CONNECTION_ERROR, str(ce))
         except Exception as e:
-            return OperationResponse(OperationResponse.UNDEFINED_ERROR, str(e))
\ No newline at end of file
+            return OperationResponse(OperationResponse.UNDEFINED_ERROR, str(e))
would reformat <ПРОЕКТ>/src/ru/hse/client/ApiClient.py
--- <ПРОЕКТ>/src/ru/hse/client/Client.py	2026-09-23 11:04:34+00:00
+++ <ПРОЕКТ>/src/ru/hse/client/Client.py	2026-12-05 14:33:54.305022+00:00
@@ -24,11 +24,11 @@
             for oe in exs:
                 if oe.response.code in [
                     OperationResponse.NULL_ARGUMENT,
                     OperationResponse.ALREADY_INITIATED,
                     OperationResponse.UNDEFINED_ERROR,
-                    OperationResponse.CONNECTION_ERROR
+                    OperationResponse.CONNECTION_ERROR,
                 ]:
                     raise oe
                 else:
                     print(oe)
         return account
@@ -42,11 +42,11 @@
                 if oe.response.code in [
                     OperationResponse.NULL_ARGUMENT,
                     OperationResponse.UNDEFINED_ERROR,
                     OperationResponse.CONNECTION_ERROR,
                     OperationResponse.ALREADY_LOGGED,
-                    OperationResponse.NO_USER_INCORRECT_PASSWORD
+                    OperationResponse.NO_USER_INCORRECT_PASSWORD,
                 ]:
                     raise oe
                 else:
                     print(oe)
         return account
@@ -60,11 +60,11 @@
                 if oe.response.code in [
                     OperationResponse.UNDEFINED_ERROR,
                     OperationResponse.NULL_ARGUMENT,
                     OperationResponse.NOT_LOGGED,
                     OperationResponse.INCORRECT_SESSION,
-                    OperationResponse.CONNECTION_ERROR
+                    OperationResponse.CONNECTION_ERROR,
                 ]:
                     raise oe
                 else:
                     print(oe)
         return result
@@ -76,28 +76,28 @@
             return response.body
         if response.code == OperationResponse.INCORRECT_RESPONSE:
             print(response)
         else:
             raise OperationException(response)
-        return float('nan')
+        return float("nan")
 
     @staticmethod
     def withdraw(account, amount):
         response = account.withdraw(amount)
         if response.code == OperationResponse.SUCCEED:
             return response.body
         if response.code == OperationResponse.INCORRECT_RESPONSE:
             print(response)
         else:
             raise OperationException(response)
-        return float('nan')
+        return float("nan")
 
     @staticmethod
     def deposit(account, amount):
         response = account.deposit(amount)
         if response.code == OperationResponse.SUCCEED:
             return response.body
         if response.code == OperationResponse.INCORRECT_RESPONSE:
             print(response)
         else:
             raise OperationException(response)
-        return float('nan')
\ No newline at end of file
+        return float("nan")
would reformat <ПРОЕКТ>/src/ru/hse/client/Client.py
--- <ПРОЕКТ>/tests/ru/hse/client/TestServerClientSystem.py	2026-09-23 11:04:36+00:00
+++ <ПРОЕКТ>/tests/ru/hse/client/TestServerClientSystem.py	2026-12-05 14:33:54.321702+00:00
@@ -39,11 +39,10 @@
             stdout=PIPE,
             stderr=PIPE,
             text=True,
         )
 
-
         _wait_port("127.0.0.1", 7000, timeout_s=12)
 
         yield "local-server"
 
         try:
@@ -67,33 +66,33 @@
 
     def setup_method(self):
         self.client = Client(os.getenv("SERVER_URL", "http://localhost:7000"), None)
 
     def test_client_register_success(self):
-        #arrange
+        # arrange
         rand_value = randint(0, 2000)
         login = f"loginRegisterCorrect_{rand_value}"
 
-        #act
+        # act
         account = self.client.register(login, "somePassword")
 
-        #assert
+        # assert
         assert account is not None
         assert account.active_session
 
         self.client.logout(account)
 
     def test_client_login_success(self):
-        #arrange
+        # arrange
         rand_value = randint(0, 2000)
         login = f"loginCorrectForRelogin_{rand_value}"
         account = self.client.register(login, "somePassword")
         self.client.logout(account)
 
-        #act
+        # act
         account = self.client.login(login, "somePassword")
 
-        #assert
+        # assert
         assert account is not None
         assert account.active_session
 
-        self.client.logout(account)
\ No newline at end of file
+        self.client.logout(account)
would reformat <ПРОЕКТ>/tests/ru/hse/client/TestServerClientSystem.py
--- <ПРОЕКТ>/tests/ru/hse/client/TestServerlessAccountManagerAuth.py	2026-09-23 11:04:36+00:00
+++ <ПРОЕКТ>/tests/ru/hse/client/TestServerlessAccountManagerAuth.py	2026-12-05 14:33:54.398592+00:00
@@ -13,183 +13,245 @@
     def setup_method(self):
         self.data_source = mock.create_autospec(IAccountDataSource)
         self.auth_source = mock.create_autospec(IAuthorizationSource)
 
     def test_login_success(self):
-        #arrange
+        # arrange
         correct_login = "user"
         correct_password = "somePassword"
         encoded_password = AccountManager.get_encoded_password(
-            correct_password)  # Предположим, что метод существует в классе или импортирован
-        correct_session = 1
-
-        #record
-        self.auth_source.login.return_value = OperationResponse(OperationResponse.SUCCEED, correct_session)
-
-        #arrange_2
-        account_manager = AccountManager(self.auth_source, self.data_source)
-
-        #act
+            correct_password
+        )  # Предположим, что метод существует в классе или импортирован
+        correct_session = 1
+
+        # record
+        self.auth_source.login.return_value = OperationResponse(
+            OperationResponse.SUCCEED, correct_session
+        )
+
+        # arrange_2
+        account_manager = AccountManager(self.auth_source, self.data_source)
+
+        # act
         account = account_manager.login(correct_login, correct_password)
 
-        #assert
+        # assert
         assert account is not None, "Account is null after succeed login"
         assert account.active_session == correct_session, "Account session is incorrect"
-        assert len(account_manager.get_exceptions()) == 0, "Exceptions should be empty after successful login"
+        assert (
+            len(account_manager.get_exceptions()) == 0
+        ), "Exceptions should be empty after successful login"
 
     def test_call_login_invalid_credentials(self):
-        #arrange
+        # arrange
         correct_login = "user"
         incorrect_password = "wrongPassword"  # Исправлено: должно отличаться от корректного пароля в коде Java (в оригинале оба были somePassword)
-        encodedIncorrect = AccountManager.get_encoded_password(incorrect_password) if hasattr(AccountManager,
-                                                                                              'get_encoded_password') else ""
-
-        #record
-        self.auth_source.login.return_value = OperationResponse(OperationResponse.NO_USER_INCORRECT_PASSWORD, None)
-
-        #arrange_2
-        account_manager = AccountManager(self.auth_source, self.data_source)
-
-        #act
+        encodedIncorrect = (
+            AccountManager.get_encoded_password(incorrect_password)
+            if hasattr(AccountManager, "get_encoded_password")
+            else ""
+        )
+
+        # record
+        self.auth_source.login.return_value = OperationResponse(
+            OperationResponse.NO_USER_INCORRECT_PASSWORD, None
+        )
+
+        # arrange_2
+        account_manager = AccountManager(self.auth_source, self.data_source)
+
+        # act
         account = account_manager.login(correct_login, incorrect_password)
         exceptions = account_manager.get_exceptions()
 
         if exceptions:
             exc = exceptions[0]
         else:
             exc = None
 
-        #assert
-        assert account is None, "Account is not null after login with invalid credentials"
-        assert len(exceptions) == 1, "AccountManager contains 0 or >1 exceptions after incorrect credentials login"
+        # assert
+        assert (
+            account is None
+        ), "Account is not null after login with invalid credentials"
+        assert (
+            len(exceptions) == 1
+        ), "AccountManager contains 0 or >1 exceptions after incorrect credentials login"
 
         if exc and isinstance(exc, OperationException):
             response = exc.response
-            assert response.code == OperationResponse.NO_USER_INCORRECT_PASSWORD, "Response code is not INCORRECT CREDENTIALS after incorrect credentials call for login"
-            assert response.body is None, "Response body is not null after incorrect credentials call of login"
+            assert (
+                response.code == OperationResponse.NO_USER_INCORRECT_PASSWORD
+            ), "Response code is not INCORRECT CREDENTIALS after incorrect credentials call for login"
+            assert (
+                response.body is None
+            ), "Response body is not null after incorrect credentials call of login"
         else:
-            raise AssertionError("Response is null after incorrect credentials call of login")
+            raise AssertionError(
+                "Response is null after incorrect credentials call of login"
+            )
 
     def test_call_login_already_logged_remote(self):
-        #arrange
+        # arrange
         correct_login = "user"
         incorrect_password = "somePassword"
         encodedIncorrect = "mocked_encoded"
         correct_session = 1
 
-        #record
-        self.auth_source.login.return_value = OperationResponse(OperationResponse.ALREADY_LOGGED, correct_session)
-
-        #arrange_2
-        account_manager = AccountManager(self.auth_source, self.data_source)
-
-        #act
+        # record
+        self.auth_source.login.return_value = OperationResponse(
+            OperationResponse.ALREADY_LOGGED, correct_session
+        )
+
+        # arrange_2
+        account_manager = AccountManager(self.auth_source, self.data_source)
+
+        # act
         account = account_manager.login(correct_login, incorrect_password)
         exceptions = account_manager.get_exceptions()
         exc = exceptions[0] if exceptions else None
 
         # Asserts
-        assert account is None, "Account не должен быть создан при уже существующей авторизации"
+        assert (
+            account is None
+        ), "Account не должен быть создан при уже существующей авторизации"
         assert len(exceptions) == 1, "Количество ошибок должно быть ровно 1"
-        assert isinstance(exc, OperationException), "Исключение должно быть типа OperationException"
-        assert exc.response.body == correct_session, f"Session_id в ответе отличается от {correct_session}"
-        assert exc.response.code == OperationResponse.ALREADY_LOGGED, "Неверный код ошибки ALREADY_LOGGED"
+        assert isinstance(
+            exc, OperationException
+        ), "Исключение должно быть типа OperationException"
+        assert (
+            exc.response.body == correct_session
+        ), f"Session_id в ответе отличается от {correct_session}"
+        assert (
+            exc.response.code == OperationResponse.ALREADY_LOGGED
+        ), "Неверный код ошибки ALREADY_LOGGED"
 
     def test_call_login_already_logged_local(self):
-        #arrange
+        # arrange
         correct_login = "user"
         incorrect_password = "somePassword"
         encodedIncorrect = "mocked_encoded"
         correct_session = 1
 
-        #record
+        # record
         self.auth_source.login.side_effect = [
             OperationResponse(OperationResponse.SUCCEED, correct_session),
-            OperationResponse(OperationResponse.ALREADY_LOGGED, correct_session)]
-
-        #arrange_2
+            OperationResponse(OperationResponse.ALREADY_LOGGED, correct_session),
+        ]
+
+        # arrange_2
         account_manager = AccountManager(self.auth_source, self.data_source)
         account_manager.login(correct_login, incorrect_password)
 
-        #act
+        # act
         account = account_manager.login(correct_login, incorrect_password)
         exceptions = account_manager.get_exceptions()
-        exc = exceptions[-1] if exceptions else None  # Последний exception после повторного вызова login
+        exc = (
+            exceptions[-1] if exceptions else None
+        )  # Последний exception после повторного вызова login
 
         # Asserts аналогичны предыдущему тесту с поправкой на локальный кеш:
-        assert account is None, "Account is not null after already logged state from local cache for login"
-        assert len(
-            exceptions) == 1, "AccountManager contains 0 or >1 errors after already logged state from local cache for login"
-        assert isinstance(exc,
-                          OperationException), "Response is null after already logged state from local cache for login"
-        assert exc.response.body == correct_session, "Response body is equal to already logged session after already logged state from local cache for login"
-        assert exc.response.code == OperationResponse.ALREADY_LOGGED, "Response code is not ALREADY LOGGED after already logged state from local cache for login"
-
-
-    #here
+        assert (
+            account is None
+        ), "Account is not null after already logged state from local cache for login"
+        assert (
+            len(exceptions) == 1
+        ), "AccountManager contains 0 or >1 errors after already logged state from local cache for login"
+        assert isinstance(
+            exc, OperationException
+        ), "Response is null after already logged state from local cache for login"
+        assert (
+            exc.response.body == correct_session
+        ), "Response body is equal to already logged session after already logged state from local cache for login"
+        assert (
+            exc.response.code == OperationResponse.ALREADY_LOGGED
+        ), "Response code is not ALREADY LOGGED after already logged state from local cache for login"
+
+    # here
     def test_logout_success(self):
         # arrange
         correct_login = "user"
         correct_password = "somePassword"
         encoded_password = AccountManager.get_encoded_password(correct_password)
         correct_session = 1
 
         # record
-        self.auth_source.login.return_value = OperationResponse(OperationResponse.SUCCEED, correct_session)
-        self.auth_source.logout.return_value = OperationResponse(OperationResponse.SUCCEED, None)
+        self.auth_source.login.return_value = OperationResponse(
+            OperationResponse.SUCCEED, correct_session
+        )
+        self.auth_source.logout.return_value = OperationResponse(
+            OperationResponse.SUCCEED, None
+        )
 
         # arrange_2
         account_manager = AccountManager(self.auth_source, self.data_source)
         account = account_manager.login(correct_login, correct_password)
 
         # act
         logout_result = account_manager.logout(account)
 
         # assert
-        assert logout_result is True, "False returned after succeed call of logout on correct state and credentials"
-        assert len(
-            account_manager.get_exceptions()) == 0, "Exceptions happens during succeed call of logout on correct state and credentials"
-
+        assert (
+            logout_result is True
+        ), "False returned after succeed call of logout on correct state and credentials"
+        assert (
+            len(account_manager.get_exceptions()) == 0
+        ), "Exceptions happens during succeed call of logout on correct state and credentials"
 
     def test_logout_not_logged_remote(self):
         # arrange
         correct_login = "user"
         correct_password = "somePassword"
         encoded_password = AccountManager.get_encoded_password(correct_password)
         correct_session = 1
 
         # record
-        self.auth_source.login.return_value = OperationResponse(OperationResponse.SUCCEED, correct_session)
-        self.auth_source.logout.return_value = OperationResponse(OperationResponse.NOT_LOGGED, None)
+        self.auth_source.login.return_value = OperationResponse(
+            OperationResponse.SUCCEED, correct_session
+        )
+        self.auth_source.logout.return_value = OperationResponse(
+            OperationResponse.NOT_LOGGED, None
+        )
 
         # arrange_2
         account_manager = AccountManager(self.auth_source, self.data_source)
         account = account_manager.login(correct_login, correct_password)
 
         # act
         logout_result = account_manager.logout(account)
         exc = account_manager.get_exceptions()[0]
 
         # assert
-        assert logout_result is False, "Logout result is true for not_logged code from remote server during logout"
-        assert len(
-            account_manager.get_exceptions()) == 1, "There are 0 or >1 exceptions for not_logged code from remote server during logout"
-        assert exc.response is not None, "Response is null for not_logged code from remote server during logout"
-        assert exc.response.body is None, "Response body is null for NOT LOGGED not_logged code from remote server during logout"
-        assert exc.response.code == OperationResponse.NOT_LOGGED, "Response code is not NOT LOGGED not_logged code from remote server during logout"
-
+        assert (
+            logout_result is False
+        ), "Logout result is true for not_logged code from remote server during logout"
+        assert (
+            len(account_manager.get_exceptions()) == 1
+        ), "There are 0 or >1 exceptions for not_logged code from remote server during logout"
+        assert (
+            exc.response is not None
+        ), "Response is null for not_logged code from remote server during logout"
+        assert (
+            exc.response.body is None
+        ), "Response body is null for NOT LOGGED not_logged code from remote server during logout"
+        assert (
+            exc.response.code == OperationResponse.NOT_LOGGED
+        ), "Response code is not NOT LOGGED not_logged code from remote server during logout"
 
     def test_logout_not_logged_local(self):
         # arrange
         correct_login = "user"
         correct_password = "somePassword"
         encoded_password = AccountManager.get_encoded_password(correct_password)
         correct_session = 1
 
         # record
-        self.auth_source.login.return_value = OperationResponse(OperationResponse.SUCCEED, correct_session)
-        self.auth_source.logout.return_value = OperationResponse(OperationResponse.SUCCEED, None)
+        self.auth_source.login.return_value = OperationResponse(
+            OperationResponse.SUCCEED, correct_session
+        )
+        self.auth_source.logout.return_value = OperationResponse(
+            OperationResponse.SUCCEED, None
+        )
 
         # arrange_2
         account_manager = AccountManager(self.auth_source, self.data_source)
         account = account_manager.login(correct_login, correct_password)
         account_manager.logout(account)  # First logout call
@@ -197,17 +259,25 @@
         # act
         logout_result = account_manager.logout(account)  # Second logout attempt
         exc = account_manager.get_exceptions()[0]
 
         # assert
-        assert logout_result is False, "Logout result is true for logout call with no account in cache"
-        assert len(
-            account_manager.get_exceptions()) == 1, "There are 0 or >1 exceptions for logout call with no account in cache"
-        assert exc.response is not None, "Response is null for logout call with no account in cache"
-        assert exc.response.body is None, "Response body is not null for logout call with no account in cache"
-        assert exc.response.code == OperationResponse.NOT_LOGGED, "Response code is not NOT LOGGED for logout call with no account in cache"
-
+        assert (
+            logout_result is False
+        ), "Logout result is true for logout call with no account in cache"
+        assert (
+            len(account_manager.get_exceptions()) == 1
+        ), "There are 0 or >1 exceptions for logout call with no account in cache"
+        assert (
+            exc.response is not None
+        ), "Response is null for logout call with no account in cache"
+        assert (
+            exc.response.body is None
+        ), "Response body is not null for logout call with no account in cache"
+        assert (
+            exc.response.code == OperationResponse.NOT_LOGGED
+        ), "Response code is not NOT LOGGED for logout call with no account in cache"
 
     def test_account_manager_init_null_argument_first(self):
         # arrange
         manager = None
         data_source = "some_data_source"  # Предполагаем, что dataSource передается как параметр в Java-версии
@@ -215,69 +285,91 @@
         # act
         with pytest.raises(OperationException) as excinfo:
             AccountManager(None, self.data_source)
 
         exc = excinfo.value
-        assert exc is not None, "Exception is null after account manager init with first null argument"
-        assert exc.response is not None, "Exception response is null after account manager init with first null argument"
-        assert exc.response.code == OperationResponse.NULL_ARGUMENT, \
-            "Exception response code is not NULL ARGUMENT after account manager init with first null argument"
-        assert exc.response.body is None, \
-            "Exception response body is not null after account manager init with first null argument"
-
+        assert (
+            exc is not None
+        ), "Exception is null after account manager init with first null argument"
+        assert (
+            exc.response is not None
+        ), "Exception response is null after account manager init with first null argument"
+        assert (
+            exc.response.code == OperationResponse.NULL_ARGUMENT
+        ), "Exception response code is not NULL ARGUMENT after account manager init with first null argument"
+        assert (
+            exc.response.body is None
+        ), "Exception response body is not null after account manager init with first null argument"
 
     def test_account_manager_init_null_argument_second(self):
         # arrange
         # act
         with pytest.raises(OperationException) as excinfo:
             AccountManager(self.auth_source, None)
 
         exc = excinfo.value
-        assert exc is not None, "Exception is null after account manager init with second null argument"
-        assert exc.response is not None, "Exception response is null after account manager init with second null argument"
-        assert exc.response.code == OperationResponse.NULL_ARGUMENT, \
-            "Exception response code is not NULL ARGUMENT after account manager init with second null argument"
-        assert exc.response.body is None, \
-            "Exception response body is not null after account manager init with second null argument"
-
+        assert (
+            exc is not None
+        ), "Exception is null after account manager init with second null argument"
+        assert (
+            exc.response is not None
+        ), "Exception response is null after account manager init with second null argument"
+        assert (
+            exc.response.code == OperationResponse.NULL_ARGUMENT
+        ), "Exception response code is not NULL ARGUMENT after account manager init with second null argument"
+        assert (
+            exc.response.body is None
+        ), "Exception response body is not null after account manager init with second null argument"
 
     def test_account_manager_init_null_argument_both(self):
         # arrange
         # act
         with pytest.raises(OperationException) as excinfo:
             AccountManager(None, None)
 
         exc = excinfo.value
-        assert exc is not None, "Exception is null after account manager init with both null arguments"
-        assert exc.response is not None, "Exception response is null after account manager init with both null arguments"
-        assert exc.response.code == OperationResponse.NULL_ARGUMENT, \
-            "Exception response code is not NULL ARGUMENT after account manager init with both null arguments"
-        assert exc.response.body is None, \
-            "Exception response body is not null after account manager init with both null arguments"
-
+        assert (
+            exc is not None
+        ), "Exception is null after account manager init with both null arguments"
+        assert (
+            exc.response is not None
+        ), "Exception response is null after account manager init with both null arguments"
+        assert (
+            exc.response.code == OperationResponse.NULL_ARGUMENT
+        ), "Exception response code is not NULL ARGUMENT after account manager init with both null arguments"
+        assert (
+            exc.response.body is None
+        ), "Exception response body is not null after account manager init with both null arguments"
 
     # Тесты для login с null аргументами
     def test_login_null_argument_first(self):
         # arrange
         account_manager = AccountManager(self.auth_source, self.data_source)
 
         # act
         account = account_manager.login(None, "password")
-        exceptions = account_manager.get_exceptions()  # Предполагаем метод get_exceptions() вместо Java-коллекции
+        exceptions = (
+            account_manager.get_exceptions()
+        )  # Предполагаем метод get_exceptions() вместо Java-коллекции
         exc = exceptions[0] if exceptions else None
 
         # Assert
-        assert account is None, "Account is not null after login call with first null argument"
-        assert len(exceptions) == 1, \
-            "There are 0 or >1 exceptions after login call with first null argument"
-        assert exc.response is not None, \
-            "Exception response is null after login call with first null argument"
-        assert exc.response.code == OperationResponse.NULL_ARGUMENT, \
-            "Exception response code is not NULL ARGUMENT after login call with first null argument"
-        assert exc.response.body is None, \
-            "Exception response body is not null after login call with first null argument"
-
+        assert (
+            account is None
+        ), "Account is not null after login call with first null argument"
+        assert (
+            len(exceptions) == 1
+        ), "There are 0 or >1 exceptions after login call with first null argument"
+        assert (
+            exc.response is not None
+        ), "Exception response is null after login call with first null argument"
+        assert (
+            exc.response.code == OperationResponse.NULL_ARGUMENT
+        ), "Exception response code is not NULL ARGUMENT after login call with first null argument"
+        assert (
+            exc.response.body is None
+        ), "Exception response body is not null after login call with first null argument"
 
     def test_login_null_argument_second(self):
         # arrange
         account_manager = AccountManager(self.auth_source, self.data_source)
 
@@ -285,16 +377,25 @@
         account = account_manager.login("user1", None)
         exceptions = account_manager.get_exceptions()
         exc = exceptions[0] if exceptions else None
 
         # assert
-        assert account is None, "Account is not null after login call with second null argument"
-        assert len(exceptions) == 1, "There are 0 or >1 exceptions after login call with second null argument"
-        assert exc.response is not None, "Exception response is null after login call with second null argument"
-        assert exc.response.code == OperationResponse.NULL_ARGUMENT, "Exception response code is not NULL ARGUMENT after login call with second null argument"
-        assert exc.response.body is None, "Exception response body is not null after login call with second null argument"
-
+        assert (
+            account is None
+        ), "Account is not null after login call with second null argument"
+        assert (
+            len(exceptions) == 1
+        ), "There are 0 or >1 exceptions after login call with second null argument"
+        assert (
+            exc.response is not None
+        ), "Exception response is null after login call with second null argument"
+        assert (
+            exc.response.code == OperationResponse.NULL_ARGUMENT
+        ), "Exception response code is not NULL ARGUMENT after login call with second null argument"
+        assert (
+            exc.response.body is None
+        ), "Exception response body is not null after login call with second null argument"
 
     def test_logout_null_account(self):
         # arrange
         account_manager = AccountManager(self.auth_source, self.data_source)
 
@@ -302,16 +403,25 @@
         logout_result = account_manager.logout(None)
         exceptions = account_manager.get_exceptions()
         exc = exceptions[0] if exceptions else None
 
         # assert
-        assert not logout_result, "Logout result is true after logout call with null argument"
-        assert len(exceptions) == 1, "There are 0 or >1 exceptions after logout call with null argument"
-        assert exc.response is not None, "Exception response is null after logout call with null argument"
-        assert exc.response.code == OperationResponse.NULL_ARGUMENT, "Exception response code is not NULL ARGUMENT after logout call with null argument"
-        assert exc.response.body is None, "Exception response body is not null after logout call with null argument"
-
+        assert (
+            not logout_result
+        ), "Logout result is true after logout call with null argument"
+        assert (
+            len(exceptions) == 1
+        ), "There are 0 or >1 exceptions after logout call with null argument"
+        assert (
+            exc.response is not None
+        ), "Exception response is null after logout call with null argument"
+        assert (
+            exc.response.code == OperationResponse.NULL_ARGUMENT
+        ), "Exception response code is not NULL ARGUMENT after logout call with null argument"
+        assert (
+            exc.response.body is None
+        ), "Exception response body is not null after logout call with null argument"
 
     def test_logout_incorrect_session(self):
         # arrange
         correct_login = "user"
         correct_password = "somePassword"
@@ -319,12 +429,16 @@
         correct_session = 1
         incorrect_session = 9
         delta_correct_deposit = 100.0
 
         # record
-        self.auth_source.login.return_value = OperationResponse(OperationResponse.SUCCEED, correct_session)
-        self.auth_source.logout.return_value = OperationResponse(OperationResponse.INCORRECT_SESSION, None)
+        self.auth_source.login.return_value = OperationResponse(
+            OperationResponse.SUCCEED, correct_session
+        )
+        self.auth_source.logout.return_value = OperationResponse(
+            OperationResponse.INCORRECT_SESSION, None
+        )
 
         # arrange_2
         account_manager = AccountManager(self.auth_source, self.data_source)
         account = account_manager.login(correct_login, correct_password)
         account.active_session = incorrect_session  # assuming activeSession is named as active_session in Python
@@ -333,10 +447,20 @@
         logout_result = account_manager.logout(account)
         exceptions = account_manager.get_exceptions()
         exc = exceptions[0] if exceptions else None
 
         # assert
-        assert not logout_result, "logout result is true for logout call with server answer INCORRECT SESSION"
-        assert len(exceptions) == 1, "There are 0 or >1 exceptions for logout call with server answer INCORRECT SESSION"
-        assert exc.response is not None, "Exception response is null for logout call with server answer INCORRECT SESSION"
-        assert exc.response.code == OperationResponse.INCORRECT_SESSION, "Exception response code is not INCORRECT SESSION for logout call with server answer INCORRECT SESSION"
-        assert exc.response.body is None, "Exception response body is not null for logout call with server answer INCORRECT SESSION"
+        assert (
+            not logout_result
+        ), "logout result is true for logout call with server answer INCORRECT SESSION"
+        assert (
+            len(exceptions) == 1
+        ), "There are 0 or >1 exceptions for logout call with server answer INCORRECT SESSION"
+        assert (
+            exc.response is not None
+        ), "Exception response is null for logout call with server answer INCORRECT SESSION"
+        assert (
+            exc.response.code == OperationResponse.INCORRECT_SESSION
+        ), "Exception response code is not INCORRECT SESSION for logout call with server answer INCORRECT SESSION"
+        assert (
+            exc.response.body is None
+        ), "Exception response body is not null for logout call with server answer INCORRECT SESSION"
would reformat <ПРОЕКТ>/tests/ru/hse/client/TestServerlessAccountManagerAuth.py
--- <ПРОЕКТ>/tests/ru/hse/client/TestServerlessAccountModuleData.py	2026-09-23 11:04:36+00:00
+++ <ПРОЕКТ>/tests/ru/hse/client/TestServerlessAccountModuleData.py	2026-12-05 14:33:54.446431+00:00
@@ -11,262 +11,331 @@
 class TestServerlessAccountModuleData:
     def setup_method(self):
         self.data_source = mock.create_autospec(IAccountDataSource)
 
     def test_deposit_no_source(self):
-        #arrange
+        # arrange
         correct_login = "user"
         correct_session = 1
         delta_correct = 100.0
         account = Account(correct_login)
         account.active_session = correct_session
 
-        #act
+        # act
         response = account.deposit(delta_correct)
 
-        #assert
-        assert response is not None, "Deposit function return is null for connection error"
-        assert response.code == OperationResponse.CONNECTION_ERROR, "Error code incorrect during deposit"
+        # assert
+        assert (
+            response is not None
+        ), "Deposit function return is null for connection error"
+        assert (
+            response.code == OperationResponse.CONNECTION_ERROR
+        ), "Error code incorrect during deposit"
         assert response.body is None, "Body should be null for connection error"
 
     def test_deposit_success(self):
-        #arrange
+        # arrange
         correct_login = "user"
         correct_session = 1
         delta_correct = 100.0
 
-        #record
-        self.data_source.deposit.return_value = OperationResponse(OperationResponse.SUCCEED, delta_correct)
-
-        #arrange_2
-        account = Account(correct_login)
-        account.init_data_storage(self.data_source)  # Метод инициализации dataSource, возможно другой название
-        account.active_session = correct_session
-
-        #act
+        # record
+        self.data_source.deposit.return_value = OperationResponse(
+            OperationResponse.SUCCEED, delta_correct
+        )
+
+        # arrange_2
+        account = Account(correct_login)
+        account.init_data_storage(
+            self.data_source
+        )  # Метод инициализации dataSource, возможно другой название
+        account.active_session = correct_session
+
+        # act
         response = account.deposit(delta_correct)
 
-        #assert
+        # assert
         assert response is not None, "Response is null for correct deposit"
-        assert response.code == OperationResponse.SUCCEED, "Response code is not succeed for correct deposit"
-        assert response.body is not None, "Response data field is null for correct deposit"
-        assert isinstance(response.body, float), "Response data field value has incorrect type for correct deposit"
-        assert math.isclose(response.body, delta_correct,
-                            rel_tol=1e-3), "Returned balance after correct deposit is not equal to value added by deposit"
+        assert (
+            response.code == OperationResponse.SUCCEED
+        ), "Response code is not succeed for correct deposit"
+        assert (
+            response.body is not None
+        ), "Response data field is null for correct deposit"
+        assert isinstance(
+            response.body, float
+        ), "Response data field value has incorrect type for correct deposit"
+        assert math.isclose(
+            response.body, delta_correct, rel_tol=1e-3
+        ), "Returned balance after correct deposit is not equal to value added by deposit"
 
     # Для параметраризованных тестов:
-    @pytest.mark.parametrize("exception_code", [
-        OperationResponse.NOT_LOGGED,
-        OperationResponse.CONNECTION_ERROR,
-        OperationResponse.UNDEFINED_ERROR,
-    ])
+    @pytest.mark.parametrize(
+        "exception_code",
+        [
+            OperationResponse.NOT_LOGGED,
+            OperationResponse.CONNECTION_ERROR,
+            OperationResponse.UNDEFINED_ERROR,
+        ],
+    )
     def test_deposit_exceptions(self, exception_code):
-        #arrange
+        # arrange
         correct_login = "user"
         correct_session = 1
         delta_correct = 100.0
 
-        #record
+        # record
         self.data_source.deposit.return_value = OperationResponse(exception_code, None)
 
-        #arrange_2
-        account = Account(correct_login)
-        account.init_data_storage(self.data_source)
-        account.active_session = correct_session
-
-        #act
+        # arrange_2
+        account = Account(correct_login)
+        account.init_data_storage(self.data_source)
+        account.active_session = correct_session
+
+        # act
         response = account.deposit(delta_correct)
 
-        #assert
+        # assert
         code_message = OperationResponse.code_to_error_message(exception_code)
-        assert response is not None, f"Response is null on deposit with system code({code_message})"
-        assert response.code == exception_code, f"Response return value is not expected system code for incorrect deposit ({code_message})"
-        assert response.body is None, f"Reponse data field is not null for server code where it needs to be so({code_message})"
+        assert (
+            response is not None
+        ), f"Response is null on deposit with system code({code_message})"
+        assert (
+            response.code == exception_code
+        ), f"Response return value is not expected system code for incorrect deposit ({code_message})"
+        assert (
+            response.body is None
+        ), f"Reponse data field is not null for server code where it needs to be so({code_message})"
 
     def test_withdraw_no_source(self):
-        #arrange
+        # arrange
         correct_login = "user"
         correct_session = 1
         delta_withdraw = 100.0
         account = Account(correct_login)
         account.active_session = correct_session  # Здесь может быть ошибка, если session не инициализирована корректно
 
-        #act
+        # act
         response = account.withdraw(delta_withdraw)
 
-        #assert
-        assert response is not None, "Response is not null for withdraw on not connected account"
-        assert response.code == OperationResponse.CONNECTION_ERROR, "Response code is not connection error for not connected account and withdraw call"
-        assert response.body is None, "Response code is not null for withdraw on not connected account"
+        # assert
+        assert (
+            response is not None
+        ), "Response is not null for withdraw on not connected account"
+        assert (
+            response.code == OperationResponse.CONNECTION_ERROR
+        ), "Response code is not connection error for not connected account and withdraw call"
+        assert (
+            response.body is None
+        ), "Response code is not null for withdraw on not connected account"
 
     def test_withdraw_no_money(self):
-        #arrange
+        # arrange
         correct_login = "user"
         correct_session = 1
         init_balance = 50.0
         delta_too_much_withdraw = 100.0
 
-        #record
-        self.data_source.withdraw.return_value = OperationResponse(OperationResponse.NO_MONEY, init_balance)
-
-        #arrange_2
+        # record
+        self.data_source.withdraw.return_value = OperationResponse(
+            OperationResponse.NO_MONEY, init_balance
+        )
+
+        # arrange_2
         account = Account(correct_login)
         account.init_data_storage(self.data_source)
         account.active_session = correct_session
 
         # Act
         response = account.withdraw(delta_too_much_withdraw)
 
         # Assert
         assert response is not None, "Response is null for too-much call on withdraw"
-        assert response.code == OperationResponse.NO_MONEY, "Response code is not NO_MONEY for too-much withdraw call"
-        assert math.isclose(response.body, init_balance,
-                            rel_tol=1e-3), "Response data is not a start balance for NO_MONEY on too-much withdraw"
+        assert (
+            response.code == OperationResponse.NO_MONEY
+        ), "Response code is not NO_MONEY for too-much withdraw call"
+        assert math.isclose(
+            response.body, init_balance, rel_tol=1e-3
+        ), "Response data is not a start balance for NO_MONEY on too-much withdraw"
 
     def test_withdraw_success(self):
-        #arrange
+        # arrange
         correct_login = "user"
         correct_session = 1
         init_balance = 100.0
         delta_correct_deposit = 100.0
         delta_correct_withdraw = 100.0
 
-        #record
-        deposit_response = OperationResponse(OperationResponse.SUCCEED, delta_correct_deposit)
-        withdraw_response = OperationResponse(OperationResponse.SUCCEED, delta_correct_deposit - delta_correct_withdraw)
+        # record
+        deposit_response = OperationResponse(
+            OperationResponse.SUCCEED, delta_correct_deposit
+        )
+        withdraw_response = OperationResponse(
+            OperationResponse.SUCCEED, delta_correct_deposit - delta_correct_withdraw
+        )
         self.data_source.deposit.return_value = deposit_response
         self.data_source.withdraw.return_value = withdraw_response
 
-        #arrange_2
+        # arrange_2
         account = Account(correct_login)
         account.init_data_storage(self.data_source)
         account.active_session = correct_session
         account.deposit(delta_correct_deposit)
 
-        #act
+        # act
         response = account.withdraw(delta_correct_withdraw)
 
-        #assert
+        # assert
         assert response is not None, "Response is null for correct withdraw"
-        assert response.code == OperationResponse.SUCCEED, "Response code is not Succeed for correct withdraw"
-        assert response.body is not None, "Response data is null when it needs to be not-null for correct withdraw"
-        assert isinstance(response.body, float), "Response data type is not Double as expected for correct withdraw"
-        assert math.isclose(response.body, delta_correct_deposit - delta_correct_withdraw, rel_tol=1e-3), \
-            "Withdraw result is not equal to deposit-withdraw for correct withdraw"
-
-    @pytest.mark.parametrize("exception_code", [
-        OperationResponse.NOT_LOGGED,
-        OperationResponse.CONNECTION_ERROR,
-        OperationResponse.UNDEFINED_ERROR
-    ])
+        assert (
+            response.code == OperationResponse.SUCCEED
+        ), "Response code is not Succeed for correct withdraw"
+        assert (
+            response.body is not None
+        ), "Response data is null when it needs to be not-null for correct withdraw"
+        assert isinstance(
+            response.body, float
+        ), "Response data type is not Double as expected for correct withdraw"
+        assert math.isclose(
+            response.body, delta_correct_deposit - delta_correct_withdraw, rel_tol=1e-3
+        ), "Withdraw result is not equal to deposit-withdraw for correct withdraw"
+
+    @pytest.mark.parametrize(
+        "exception_code",
+        [
+            OperationResponse.NOT_LOGGED,
+            OperationResponse.CONNECTION_ERROR,
+            OperationResponse.UNDEFINED_ERROR,
+        ],
+    )
     def test_withdraw_exceptions(self, exception_code):
-        #arrange
+        # arrange
         correct_login = "user"
         correct_session = 1
         init_balance = 50.0
         delta_correct_withdraw = 100.0
 
-        #record
+        # record
         self.data_source.withdraw.return_value = OperationResponse(exception_code, None)
 
-        #arrange_2
-        account = Account(correct_login)
-        account.init_data_storage(self.data_source)
-        account.active_session = correct_session
-
-        #act
+        # arrange_2
+        account = Account(correct_login)
+        account.init_data_storage(self.data_source)
+        account.active_session = correct_session
+
+        # act
         response = account.withdraw(delta_correct_withdraw)
 
-        #assert
-        assert response is not None, (
-            f"Response is null for withdraw with server code ({OperationResponse.code_to_error_message(exception_code)})"
-        )
-        assert response.code == exception_code, (
-            f"Response code is not equal to server code for withdraw with server code ({OperationResponse.code_to_error_message(exception_code)})"
-        )
-        assert response.body is None, (
-            f"Withdraw result body not null for server code {OperationResponse.code_to_error_message(exception_code)}"
-        )
+        # assert
+        assert (
+            response is not None
+        ), f"Response is null for withdraw with server code ({OperationResponse.code_to_error_message(exception_code)})"
+        assert (
+            response.code == exception_code
+        ), f"Response code is not equal to server code for withdraw with server code ({OperationResponse.code_to_error_message(exception_code)})"
+        assert (
+            response.body is None
+        ), f"Withdraw result body not null for server code {OperationResponse.code_to_error_message(exception_code)}"
 
     def test_get_balance_no_source(self):
-        #arrange
-        correct_login = "user"
-        correct_session = 1
-        account = Account(correct_login)
-        account.active_session = correct_session
-
-        #act
+        # arrange
+        correct_login = "user"
+        correct_session = 1
+        account = Account(correct_login)
+        account.active_session = correct_session
+
+        # act
         response = account.get_balance()
 
-        #assert
-        assert response is not None, (
-            "Response is null for getBalance on not connected account"
-        )
-        assert response.code == OperationResponse.CONNECTION_ERROR, (
-            f"Expected CONNECTION_ERROR but got Connection error in getBalance test"
-        )
-        assert response.body is None, (
-            "Response data body should be None when no dataSource initialized"
-        )
+        # assert
+        assert (
+            response is not None
+        ), "Response is null for getBalance on not connected account"
+        assert (
+            response.code == OperationResponse.CONNECTION_ERROR
+        ), f"Expected CONNECTION_ERROR but got Connection error in getBalance test"
+        assert (
+            response.body is None
+        ), "Response data body should be None when no dataSource initialized"
 
     def test_get_balance_success(self):
-        #arrange
+        # arrange
         correct_login = "user"
         correct_session = 1
         init_balance = 50.0
 
-        #record
-        self.data_source.get_balance.return_value = OperationResponse(OperationResponse.SUCCEED, init_balance)
-
-        #arrange_2
-        account = Account(correct_login)
-        account.init_data_storage(self.data_source)
-        account.active_session = correct_session
-
-        #act
+        # record
+        self.data_source.get_balance.return_value = OperationResponse(
+            OperationResponse.SUCCEED, init_balance
+        )
+
+        # arrange_2
+        account = Account(correct_login)
+        account.init_data_storage(self.data_source)
+        account.active_session = correct_session
+
+        # act
         response = account.get_balance()
 
         assert response is not None, "Response is null for correct getBalance"
-        assert response.code == OperationResponse.SUCCEED, "Response code is not succeed for correct getBalance"
-        assert response.body is not None, "Response data is null where it needs to be not null for correct getBalance"
-        assert isinstance(response.body, float), "Response data have incorrect type for correct getBalance"
-        assert math.isclose(response.body, init_balance,
-                            rel_tol=1e-3), "Response data is not equal to balance according to correct getBalance"
+        assert (
+            response.code == OperationResponse.SUCCEED
+        ), "Response code is not succeed for correct getBalance"
+        assert (
+            response.body is not None
+        ), "Response data is null where it needs to be not null for correct getBalance"
+        assert isinstance(
+            response.body, float
+        ), "Response data have incorrect type for correct getBalance"
+        assert math.isclose(
+            response.body, init_balance, rel_tol=1e-3
+        ), "Response data is not equal to balance according to correct getBalance"
 
     # Параметризованный тест для проверки исключений
-    @pytest.mark.parametrize("exception_code", [
-        OperationResponse.NOT_LOGGED,
-        OperationResponse.CONNECTION_ERROR,
-        OperationResponse.UNDEFINED_ERROR
-    ])
+    @pytest.mark.parametrize(
+        "exception_code",
+        [
+            OperationResponse.NOT_LOGGED,
+            OperationResponse.CONNECTION_ERROR,
+            OperationResponse.UNDEFINED_ERROR,
+        ],
+    )
     def test_get_balance_exceptions(self, exception_code):
-        #arrange
+        # arrange
         correct_login = "user"
         correct_session = 1
         init_balance = 50.0
 
-        #record
+        # record
         error_response = OperationResponse(exception_code, None)
         self.data_source.get_balance.return_value = error_response
 
-        #arrange_2
-        account = Account(correct_login)
-        account.init_data_storage(self.data_source)
-        account.active_session = correct_session
-
-        #act
+        # arrange_2
+        account = Account(correct_login)
+        account.init_data_storage(self.data_source)
+        account.active_session = correct_session
+
+        # act
         response = account.get_balance()
 
-        #assert
-        assert response is not None, f"Response is null for getBalance with server code {OperationResponse.code_to_error_message(exception_code)}"
-        assert response.code == exception_code, f"Response code is not equal to server code for getBalance with server code ({OperationResponse.code_to_error_message(exception_code)})"
-        assert response.body is None, f"Response data is not null for getBalance with server code ({OperationResponse.code_to_error_message(exception_code)})"
+        # assert
+        assert (
+            response is not None
+        ), f"Response is null for getBalance with server code {OperationResponse.code_to_error_message(exception_code)}"
+        assert (
+            response.code == exception_code
+        ), f"Response code is not equal to server code for getBalance with server code ({OperationResponse.code_to_error_message(exception_code)})"
+        assert (
+            response.body is None
+        ), f"Response data is not null for getBalance with server code ({OperationResponse.code_to_error_message(exception_code)})"
 
     def test_account_get_login(self):
-        #arrange
-        correct_login = "user"
-
-        #act
-        account = Account(correct_login)
-
-        #assert
-        assert correct_login == account.get_login(), "account login is not equal to passed throw constructor"
+        # arrange
+        correct_login = "user"
+
+        # act
+        account = Account(correct_login)
+
+        # assert
+        assert (
+            correct_login == account.get_login()
+        ), "account login is not equal to passed throw constructor"
would reformat <ПРОЕКТ>/tests/ru/hse/client/TestServerlessAccountModuleData.py
--- <ПРОЕКТ>/tests/ru/hse/client/TestServerlessClientIntegrationAuth.py	2026-09-23 11:04:36+00:00
+++ <ПРОЕКТ>/tests/ru/hse/client/TestServerlessClientIntegrationAuth.py	2026-12-05 14:33:54.489596+00:00
@@ -1,6 +1,5 @@
-
 import pytest
 from unittest import mock
 
 from ru.hse.OperationException import OperationException
 from ru.hse.Account import Account
@@ -8,136 +7,172 @@
 from ru.hse.client.AccountManager import AccountManager
 from ru.hse.client.Client import Client
 from ru.hse.IAuthorizationSource import IAuthorizationSource
 from ru.hse.IAccountDataSource import IAccountDataSource
 
+
 class TestServerlessClientIntegrationAuth:
     def setup_method(self):
         self.data_source = mock.create_autospec(IAccountDataSource)
         self.auth_source = mock.create_autospec(IAuthorizationSource)
 
-
     def test_client_login_correct_success(self):
-        #arrange
-        correct_login = "someLogin"
-        correct_password = "somePassword"
-        encoded_password = AccountManager.get_encoded_password(correct_password)
-        session_id = 1
-
-        #record
-        self.auth_source.login.return_value = OperationResponse(OperationResponse.SUCCEED, session_id)
-
-        #arrange_2
-        client = Client(self.auth_source, self.data_source)
-
-        #act
+        # arrange
+        correct_login = "someLogin"
+        correct_password = "somePassword"
+        encoded_password = AccountManager.get_encoded_password(correct_password)
+        session_id = 1
+
+        # record
+        self.auth_source.login.return_value = OperationResponse(
+            OperationResponse.SUCCEED, session_id
+        )
+
+        # arrange_2
+        client = Client(self.auth_source, self.data_source)
+
+        # act
         account = client.login(correct_login, correct_password)
 
-        #assert
+        # assert
         assert account is not None, "Account is null after succeed login"
-        assert account.active_session == session_id, "Active session incorrect after correct login"
-
-    @pytest.mark.parametrize("exception_code", [
-        OperationResponse.CONNECTION_ERROR,
-        OperationResponse.NO_USER_INCORRECT_PASSWORD,
-        OperationResponse.ALREADY_LOGGED
-    ])
+        assert (
+            account.active_session == session_id
+        ), "Active session incorrect after correct login"
+
+    @pytest.mark.parametrize(
+        "exception_code",
+        [
+            OperationResponse.CONNECTION_ERROR,
+            OperationResponse.NO_USER_INCORRECT_PASSWORD,
+            OperationResponse.ALREADY_LOGGED,
+        ],
+    )
     def test_client_login_exceptions(self, exception_code):
-        #arrange
-        correct_login = "someLogin"
-        correct_password = "somePassword"
-        encoded_password = AccountManager.get_encoded_password(correct_password)
-        session_id = 1
-
-        #record
-        self.auth_source.login.return_value = OperationResponse(exception_code, session_id)
-
-        #arrange_2
-        client = Client(self.auth_source, self.data_source)
-
-        #act
+        # arrange
+        correct_login = "someLogin"
+        correct_password = "somePassword"
+        encoded_password = AccountManager.get_encoded_password(correct_password)
+        session_id = 1
+
+        # record
+        self.auth_source.login.return_value = OperationResponse(
+            exception_code, session_id
+        )
+
+        # arrange_2
+        client = Client(self.auth_source, self.data_source)
+
+        # act
         with pytest.raises(OperationException) as excinfo:
-            client.login(correct_login, correct_password)#, f"Exception not thrown after some server code({OperationResponse.code_to_error_message(exception_code)})"
-
-        #assert
-        assert excinfo.value.response.code == exception_code, "Exception code is not relevant to server answer"
+            client.login(
+                correct_login, correct_password
+            )  # , f"Exception not thrown after some server code({OperationResponse.code_to_error_message(exception_code)})"
+
+        # assert
+        assert (
+            excinfo.value.response.code == exception_code
+        ), "Exception code is not relevant to server answer"
 
     def test_client_logout_login_correct_success(self):
-        #arrange
-        correct_login = "someLogin"
-        correct_password = "somePassword"
-        encoded_password = AccountManager.get_encoded_password(correct_password)
-        session_id = 1
-
-        #record
-        self.auth_source.login.return_value = OperationResponse(OperationResponse.SUCCEED, session_id)
-        self.auth_source.logout.return_value = OperationResponse(OperationResponse.SUCCEED, None)
-        self.auth_source.login.return_value = OperationResponse(OperationResponse.SUCCEED, session_id)
-
-
-        #arrange_2
+        # arrange
+        correct_login = "someLogin"
+        correct_password = "somePassword"
+        encoded_password = AccountManager.get_encoded_password(correct_password)
+        session_id = 1
+
+        # record
+        self.auth_source.login.return_value = OperationResponse(
+            OperationResponse.SUCCEED, session_id
+        )
+        self.auth_source.logout.return_value = OperationResponse(
+            OperationResponse.SUCCEED, None
+        )
+        self.auth_source.login.return_value = OperationResponse(
+            OperationResponse.SUCCEED, session_id
+        )
+
+        # arrange_2
         client = Client(self.auth_source, self.data_source)
         a = client.login(correct_login, correct_password)
         client.logout(a)
 
-        #act
-        a = client.login(correct_login, correct_password)
-
-        #assert
-        assert a is not None, "Login - logout - login sequence needs to be succeed but it is not"
+        # act
+        a = client.login(correct_login, correct_password)
+
+        # assert
+        assert (
+            a is not None
+        ), "Login - logout - login sequence needs to be succeed but it is not"
 
     def test_client_login_login_already_logged(self):
-        #arrange
-        correct_login = "someLogin"
-        correct_password = "somePassword"
-        encoded_password = AccountManager.get_encoded_password(correct_password)
-        session_id = 1
-
-        #record
+        # arrange
+        correct_login = "someLogin"
+        correct_password = "somePassword"
+        encoded_password = AccountManager.get_encoded_password(correct_password)
+        session_id = 1
+
+        # record
         self.auth_source.login.side_effect = [
             OperationResponse(OperationResponse.SUCCEED, session_id),
-            OperationResponse(OperationResponse.ALREADY_LOGGED, None)
+            OperationResponse(OperationResponse.ALREADY_LOGGED, None),
         ]
 
-        #arrange_2
+        # arrange_2
         client = Client(self.auth_source, self.data_source)
         client.login(correct_login, correct_password)
 
-        #act
+        # act
         with pytest.raises(OperationException) as excinfo:
-            client.login(correct_login, correct_password), "Exception not thrown for login after some server code(" + OperationResponse.code_to_error_message(OperationResponse.ALREADY_LOGGED) + ")"
-
-        #assert
+            client.login(
+                correct_login, correct_password
+            ), "Exception not thrown for login after some server code(" + OperationResponse.code_to_error_message(
+                OperationResponse.ALREADY_LOGGED
+            ) + ")"
+
+        # assert
         exc = excinfo.value
-        assert exc.response.code == OperationResponse.ALREADY_LOGGED, "Logout failed after succeed local login"
+        assert (
+            exc.response.code == OperationResponse.ALREADY_LOGGED
+        ), "Logout failed after succeed local login"
 
     # clientLogoutNotLoggedRemote
     def test_client_logout_not_logged_remote(self):
-        #arrange
-        correct_login = "someLogin"
-        correct_password = "somePassword"
-        encoded_password = AccountManager.get_encoded_password(correct_password)
-        session_id = 1
-
-        #record
-        self.auth_source.login.return_value = OperationResponse(OperationResponse.SUCCEED, session_id)
-        self.auth_source.logout.return_value = OperationResponse(OperationResponse.NOT_LOGGED, None)
-
-        #arrange_2
-        client = Client(self.auth_source, self.data_source)
-        a = client.login(correct_login, correct_password)
-
-        #act
+        # arrange
+        correct_login = "someLogin"
+        correct_password = "somePassword"
+        encoded_password = AccountManager.get_encoded_password(correct_password)
+        session_id = 1
+
+        # record
+        self.auth_source.login.return_value = OperationResponse(
+            OperationResponse.SUCCEED, session_id
+        )
+        self.auth_source.logout.return_value = OperationResponse(
+            OperationResponse.NOT_LOGGED, None
+        )
+
+        # arrange_2
+        client = Client(self.auth_source, self.data_source)
+        a = client.login(correct_login, correct_password)
+
+        # act
         with pytest.raises(OperationException) as excinfo:
             client.logout(a)
 
         exc = excinfo.value
 
-        #assert
-        assert exc is not None, "server returned not logged logout is not resulted by non-empty exeption"
-        assert exc.response is not None, "server returned not logged logout causes null response"
-        assert exc.response.code == OperationResponse.NOT_LOGGED, "server returned not logged logout causes non NOT LOGGER return code"
+        # assert
+        assert (
+            exc is not None
+        ), "server returned not logged logout is not resulted by non-empty exeption"
+        assert (
+            exc.response is not None
+        ), "server returned not logged logout causes null response"
+        assert (
+            exc.response.code == OperationResponse.NOT_LOGGED
+        ), "server returned not logged logout causes non NOT LOGGER return code"
 
     def test_client_logout_not_logged_local(self):
         # arrange
         correct_login = "someLogin"
         correct_password = "somePassword"
@@ -152,87 +187,114 @@
         with pytest.raises(OperationException) as exc_info:
             client.logout(a)
 
         # assert
         exc = exc_info.value
-        assert exc is not None, "not logged logout is not resulted by non-empty exeption"
+        assert (
+            exc is not None
+        ), "not logged logout is not resulted by non-empty exeption"
         assert exc.response is not None, "not logged logout causes null response"
-        assert exc.response.code == OperationResponse.NOT_LOGGED, "not logged logout causes non NOT LOGGER return code"
+        assert (
+            exc.response.code == OperationResponse.NOT_LOGGED
+        ), "not logged logout causes non NOT LOGGER return code"
 
     def test_client_logout_logged_success(self):
         # arrange
         correct_login = "someLogin"
         correct_password = "somePassword"
         encoded_password = AccountManager.get_encoded_password(correct_password)
         session_id = 1
 
         # record
-        self.auth_source.login.return_value = OperationResponse(OperationResponse.SUCCEED, session_id)
-        self.auth_source.logout.return_value = OperationResponse(OperationResponse.SUCCEED, None)
-
-        #arrange_2
+        self.auth_source.login.return_value = OperationResponse(
+            OperationResponse.SUCCEED, session_id
+        )
+        self.auth_source.logout.return_value = OperationResponse(
+            OperationResponse.SUCCEED, None
+        )
+
+        # arrange_2
         client = Client(self.auth_source, self.data_source)
         a = client.login(correct_login, correct_password)
 
         # act
         result = client.logout(a)
 
         # assert
         assert result is True, "Logout not succeed but it tends to be so"
 
-    @pytest.mark.parametrize("exception_code", [
-        OperationResponse.CONNECTION_ERROR,
-        OperationResponse.UNDEFINED_ERROR,
-    ])
+    @pytest.mark.parametrize(
+        "exception_code",
+        [
+            OperationResponse.CONNECTION_ERROR,
+            OperationResponse.UNDEFINED_ERROR,
+        ],
+    )
     def test_client_logout_exceptions(self, exception_code):
         # arrange
         correct_login = "someLogin"
         correct_password = "somePassword"
         encoded_password = AccountManager.get_encoded_password(correct_password)
         session_id = 1
 
         # record
-        self.auth_source.login.return_value = OperationResponse(OperationResponse.SUCCEED, session_id)
+        self.auth_source.login.return_value = OperationResponse(
+            OperationResponse.SUCCEED, session_id
+        )
         self.auth_source.logout.return_value = OperationResponse(exception_code, None)
 
-        #arrange_2
+        # arrange_2
         client = Client(self.auth_source, self.data_source)
         a = client.login(correct_login, correct_password)
 
         # act
         with pytest.raises(OperationException) as exc_info:
-            client.logout(a), f"Exception not thrown for logout after some server code({OperationResponse.code_to_error_message(exception_code)})"
+            client.logout(
+                a
+            ), f"Exception not thrown for logout after some server code({OperationResponse.code_to_error_message(exception_code)})"
 
         # assert
         exc = exc_info.value
-        assert exc.response is not None, "Exception responce object is null after incorrect login"
-        assert exc.response.code == exception_code, "Exception code is not relevant to server answer"
+        assert (
+            exc.response is not None
+        ), "Exception responce object is null after incorrect login"
+        assert (
+            exc.response.code == exception_code
+        ), "Exception code is not relevant to server answer"
 
     def test_client_double_logout_logged_success(self):
-        #arrange
-        correct_login = "someLogin"
-        correct_password = "somePassword"
-        encoded_password = AccountManager.get_encoded_password(correct_password)  # Предположим, что метод get_encoded_password имитирован или существует в классе (используется как есть)
-        session_id = 1
-
-        #record
-        self.auth_source.login.return_value = OperationResponse(OperationResponse.SUCCEED, session_id)
+        # arrange
+        correct_login = "someLogin"
+        correct_password = "somePassword"
+        encoded_password = AccountManager.get_encoded_password(
+            correct_password
+        )  # Предположим, что метод get_encoded_password имитирован или существует в классе (используется как есть)
+        session_id = 1
+
+        # record
+        self.auth_source.login.return_value = OperationResponse(
+            OperationResponse.SUCCEED, session_id
+        )
         self.auth_source.logout.side_effect = [
             OperationResponse(OperationResponse.SUCCEED, None),
-            OperationResponse(OperationResponse.NOT_LOGGED, None)
+            OperationResponse(OperationResponse.NOT_LOGGED, None),
         ]
 
-        #arrange_2
+        # arrange_2
         client = Client(self.auth_source, self.data_source)
         account = client.login(correct_login, correct_password)
         client.logout(account)
 
-        #act
+        # act
         with pytest.raises(OperationException) as exc_info:
             client.logout(account)
 
         exc = exc_info.value
 
-        #assert
-        assert exc is not None, "second attempt logout is not resulted by non-empty exeption"
+        # assert
+        assert (
+            exc is not None
+        ), "second attempt logout is not resulted by non-empty exeption"
         assert exc.response is not None, "second attempt logout causes null response"
-        assert exc.response.code == OperationResponse.NOT_LOGGED, "second attempt logout causes non NOT LOGGER return code"
\ No newline at end of file
+        assert (
+            exc.response.code == OperationResponse.NOT_LOGGED
+        ), "second attempt logout causes non NOT LOGGER return code"
would reformat <ПРОЕКТ>/tests/ru/hse/client/TestServerlessClientIntegrationAuth.py
--- <ПРОЕКТ>/tests/ru/hse/client/TestServerlessClientIntegrationData.py	2026-09-23 11:04:36+00:00
+++ <ПРОЕКТ>/tests/ru/hse/client/TestServerlessClientIntegrationData.py	2026-12-05 14:33:54.597845+00:00
@@ -1,6 +1,5 @@
-
 import pytest
 from unittest import mock
 
 from ru.hse.OperationException import OperationException
 from ru.hse.client.Client import Client
@@ -14,170 +13,227 @@
     def setup_method(self):
         self.data_source = mock.create_autospec(IAccountDataSource)
         self.auth_source = mock.create_autospec(IAuthorizationSource)
 
     def test_client_get_balance_correct_success(self):
-        #arrange
-        correct_login = "someLogin"
-        correct_password = "somePassword"
-        encoded_password = AccountManager.get_encoded_password(correct_password)
-        session_id = 1
-        start_balance = 0.0
-
-        #record (имитируем поведение)
-        self.auth_source.login.return_value = OperationResponse(OperationResponse.SUCCEED, session_id)
-        self.data_source.get_balance.return_value = OperationResponse(OperationResponse.SUCCEED, start_balance)
-
-        #arrange_2
-        client = Client(self.auth_source, self.data_source)
-        a = client.login(correct_login, correct_password)
-
-        #act
-        ret_balance = Client.get_balance(a)  # сохраняем оригинальное имя метода getBalance в camelCase как есть
-
-        #assert (сохраняем оригинальный текст)
+        # arrange
+        correct_login = "someLogin"
+        correct_password = "somePassword"
+        encoded_password = AccountManager.get_encoded_password(correct_password)
+        session_id = 1
+        start_balance = 0.0
+
+        # record (имитируем поведение)
+        self.auth_source.login.return_value = OperationResponse(
+            OperationResponse.SUCCEED, session_id
+        )
+        self.data_source.get_balance.return_value = OperationResponse(
+            OperationResponse.SUCCEED, start_balance
+        )
+
+        # arrange_2
+        client = Client(self.auth_source, self.data_source)
+        a = client.login(correct_login, correct_password)
+
+        # act
+        ret_balance = Client.get_balance(
+            a
+        )  # сохраняем оригинальное имя метода getBalance в camelCase как есть
+
+        # assert (сохраняем оригинальный текст)
         assert start_balance == ret_balance, "Start balance not equal to expected one"
 
     def test_client_get_balance_local_not_logged_exceptions(self):
-        #arrange
-        correct_login = "someLogin"
-        correct_password = "somePassword"
-        encoded_password = AccountManager.get_encoded_password(correct_password)
-        session_id = 1
-        start_balance = 0.0
-
-        #record
-        self.auth_source.login.return_value = OperationResponse(OperationResponse.SUCCEED, session_id)
-        self.auth_source.logout.return_value = OperationResponse(OperationResponse.SUCCEED, None)
-        self.data_source.get_balance.return_value = OperationResponse(OperationResponse.NOT_LOGGED, start_balance)
-
-        #arrange_2
+        # arrange
+        correct_login = "someLogin"
+        correct_password = "somePassword"
+        encoded_password = AccountManager.get_encoded_password(correct_password)
+        session_id = 1
+        start_balance = 0.0
+
+        # record
+        self.auth_source.login.return_value = OperationResponse(
+            OperationResponse.SUCCEED, session_id
+        )
+        self.auth_source.logout.return_value = OperationResponse(
+            OperationResponse.SUCCEED, None
+        )
+        self.data_source.get_balance.return_value = OperationResponse(
+            OperationResponse.NOT_LOGGED, start_balance
+        )
+
+        # arrange_2
         client = Client(self.auth_source, self.data_source)
         a = client.login(correct_login, correct_password)
         client.logout(a)
 
-        #act & assert (сохраняем оригинальный текст с Java-шаблонами)
+        # act & assert (сохраняем оригинальный текст с Java-шаблонами)
         with pytest.raises(OperationException) as excinfo:
             Client.get_balance(
-                a), "Exception not thrown for getBalance after some server code(" + OperationResponse.code_to_error_message(
-                OperationResponse.NOT_LOGGED) + ")"
+                a
+            ), "Exception not thrown for getBalance after some server code(" + OperationResponse.code_to_error_message(
+                OperationResponse.NOT_LOGGED
+            ) + ")"
         exc = excinfo.value
 
-        #assert (сохраняем оригинальный текст)
-        assert exc.response is not None, "Exception responce is null during incorrect getBalance"
-        assert exc.response.code == OperationResponse.NOT_LOGGED, "Exception code is not relevant to server answer during incorrect getBalance"
-
-    @pytest.mark.parametrize("exception_code", [
-        OperationResponse.NOT_LOGGED,
-        OperationResponse.CONNECTION_ERROR,
-        OperationResponse.UNDEFINED_ERROR
-    ])
+        # assert (сохраняем оригинальный текст)
+        assert (
+            exc.response is not None
+        ), "Exception responce is null during incorrect getBalance"
+        assert (
+            exc.response.code == OperationResponse.NOT_LOGGED
+        ), "Exception code is not relevant to server answer during incorrect getBalance"
+
+    @pytest.mark.parametrize(
+        "exception_code",
+        [
+            OperationResponse.NOT_LOGGED,
+            OperationResponse.CONNECTION_ERROR,
+            OperationResponse.UNDEFINED_ERROR,
+        ],
+    )
     def test_client_get_balance_exceptions(self, exception_code):
-        #arrange
-        correct_login = "someLogin"
-        correct_password = "somePassword"
-        encoded_password = AccountManager.get_encoded_password(correct_password)
-        session_id = 1
-        start_balance = 0.0
-
-        #record
-        self.auth_source.login.return_value = OperationResponse(OperationResponse.SUCCEED, session_id)
-        self.data_source.get_balance.return_value = OperationResponse(exception_code, start_balance)
-
-        #arrange_2
-        client = Client(self.auth_source, self.data_source)
-        a = client.login(correct_login, correct_password)
-
-        #act & assert (сохраняем оригинальный текст с Java-шаблонами и параметризацию)
+        # arrange
+        correct_login = "someLogin"
+        correct_password = "somePassword"
+        encoded_password = AccountManager.get_encoded_password(correct_password)
+        session_id = 1
+        start_balance = 0.0
+
+        # record
+        self.auth_source.login.return_value = OperationResponse(
+            OperationResponse.SUCCEED, session_id
+        )
+        self.data_source.get_balance.return_value = OperationResponse(
+            exception_code, start_balance
+        )
+
+        # arrange_2
+        client = Client(self.auth_source, self.data_source)
+        a = client.login(correct_login, correct_password)
+
+        # act & assert (сохраняем оригинальный текст с Java-шаблонами и параметризацию)
         with pytest.raises(OperationException) as excinfo:
             Client.get_balance(
-                a), "Exception not thrown for getBalance after some server code(" + OperationResponse.code_to_error_message(
-                exception_code) + ")"
+                a
+            ), "Exception not thrown for getBalance after some server code(" + OperationResponse.code_to_error_message(
+                exception_code
+            ) + ")"
         exc = excinfo.value
 
-        #assert (сохраняем оригинальный текст)
+        # assert (сохраняем оригинальный текст)
         error_message = OperationResponse.code_to_error_message(
-            exception_code)  # сохраняем оригинальное имя метода codeToErrorMessage как есть
-        assert exc.response is not None, f"Exception responce is null during exceptio({error_message}) on getBalance"
-        assert exc.response.code == exception_code, f"Exception code is not relevant to server answer during exceptio({error_message}) on getBalance"
+            exception_code
+        )  # сохраняем оригинальное имя метода codeToErrorMessage как есть
+        assert (
+            exc.response is not None
+        ), f"Exception responce is null during exceptio({error_message}) on getBalance"
+        assert (
+            exc.response.code == exception_code
+        ), f"Exception code is not relevant to server answer during exceptio({error_message}) on getBalance"
 
     def test_client_deposit_correct_success(self):
-        #arrange
+        # arrange
         correct_login = "someLogin"
         correct_password = "somePassword"
         encoded_password = AccountManager.get_encoded_password(correct_password)
         session_id = 1
         delta_correct_deposit = 100.0
 
-        #record
-        self.auth_source.login.return_value = OperationResponse(OperationResponse.SUCCEED, session_id)
-        self.data_source.deposit.return_value = OperationResponse(OperationResponse.SUCCEED, delta_correct_deposit)
-
-        #arrange_2
-        client = Client(self.auth_source, self.data_source)
-        a = client.login(correct_login, correct_password)
-
-        #act
+        # record
+        self.auth_source.login.return_value = OperationResponse(
+            OperationResponse.SUCCEED, session_id
+        )
+        self.data_source.deposit.return_value = OperationResponse(
+            OperationResponse.SUCCEED, delta_correct_deposit
+        )
+
+        # arrange_2
+        client = Client(self.auth_source, self.data_source)
+        a = client.login(correct_login, correct_password)
+
+        # act
         ret_balance = client.deposit(a, delta_correct_deposit)
 
-        #assert
-        assert ret_balance == delta_correct_deposit, "returned balance after correct deposit not equal to expected one"
+        # assert
+        assert (
+            ret_balance == delta_correct_deposit
+        ), "returned balance after correct deposit not equal to expected one"
 
     def test_client_deposit_correct_get_balance_test_success(self):
-        #arrange
+        # arrange
         correct_login = "someLogin"
         correct_password = "somePassword"
         encoded_password = AccountManager.get_encoded_password(correct_password)
         session_id = 1
         delta_correct_deposit = 100.0
 
-        #record
-        self.auth_source.login.return_value = OperationResponse(OperationResponse.SUCCEED, session_id)
-        self.data_source.deposit.return_value = OperationResponse(OperationResponse.SUCCEED, delta_correct_deposit)
-        self.data_source.get_balance.return_value = OperationResponse(OperationResponse.SUCCEED, delta_correct_deposit)
-
-        #arrange_2
+        # record
+        self.auth_source.login.return_value = OperationResponse(
+            OperationResponse.SUCCEED, session_id
+        )
+        self.data_source.deposit.return_value = OperationResponse(
+            OperationResponse.SUCCEED, delta_correct_deposit
+        )
+        self.data_source.get_balance.return_value = OperationResponse(
+            OperationResponse.SUCCEED, delta_correct_deposit
+        )
+
+        # arrange_2
         client = Client(self.auth_source, self.data_source)
         a = client.login(correct_login, correct_password)
         client.deposit(a, delta_correct_deposit)  # act part of deposit
 
-        #act for get balance
+        # act for get balance
         ret_balance = client.get_balance(a)
 
-        #assert
-        assert ret_balance == delta_correct_deposit, "getBalance after correct deposit not equal to expected one"
+        # assert
+        assert (
+            ret_balance == delta_correct_deposit
+        ), "getBalance after correct deposit not equal to expected one"
 
     def test_client_deposit_local_not_logged_exception(self):
-        #arrange
+        # arrange
         correct_login = "someLogin"
         correct_password = "somePassword"
         encoded_password = AccountManager.get_encoded_password(correct_password)
         session_id = 1
         start_balance = 0.0
         delta_correct_deposit = 100.0
 
-        #record
-        self.auth_source.login.return_value = OperationResponse(OperationResponse.SUCCEED, session_id)
-        self.auth_source.logout.return_value = OperationResponse(OperationResponse.SUCCEED, None)
-        self.data_source.deposit.return_value = OperationResponse(OperationResponse.NOT_LOGGED, None)
-
-        #arrange_2
+        # record
+        self.auth_source.login.return_value = OperationResponse(
+            OperationResponse.SUCCEED, session_id
+        )
+        self.auth_source.logout.return_value = OperationResponse(
+            OperationResponse.SUCCEED, None
+        )
+        self.data_source.deposit.return_value = OperationResponse(
+            OperationResponse.NOT_LOGGED, None
+        )
+
+        # arrange_2
         client = Client(self.auth_source, self.data_source)
         a = client.login(correct_login, correct_password)
         client.logout(a)  # perform logout
 
-        #act
+        # act
         with pytest.raises(OperationException) as excinfo:
-            client.deposit(a,
-                           delta_correct_deposit), "Exception not thrown for deposit after some server code(" + OperationResponse.code_to_error_message(
-                OperationResponse.NOT_LOGGED) + ")"
+            client.deposit(
+                a, delta_correct_deposit
+            ), "Exception not thrown for deposit after some server code(" + OperationResponse.code_to_error_message(
+                OperationResponse.NOT_LOGGED
+            ) + ")"
         exc = excinfo.value
 
-        #assert
-        assert exc.response is not None, "Exception responce is null for exception on incorrect deposit"
-        assert exc.response.code == OperationResponse.NOT_LOGGED, (
-            "Exception code is not relevant to server answer for exception on incorrect deposit")
+        # assert
+        assert (
+            exc.response is not None
+        ), "Exception responce is null for exception on incorrect deposit"
+        assert (
+            exc.response.code == OperationResponse.NOT_LOGGED
+        ), "Exception code is not relevant to server answer for exception on incorrect deposit"
 
     def test_client_deposit_not_logged_exception_get_balance(self):
         # arrange
         correct_login = "someLogin"
         correct_password = "somePassword"
@@ -185,15 +241,25 @@
         session_id = 1
         start_balance = 0.0
         delta_correct_deposit = 100.0
 
         # record
-        self.auth_source.login.return_value = OperationResponse(OperationResponse.SUCCEED, session_id)
-        self.auth_source.logout.return_value = OperationResponse(OperationResponse.SUCCEED, None)
-        self.data_source.deposit.return_value = OperationResponse(OperationResponse.NOT_LOGGED, None)
-        self.auth_source.login.return_value = OperationResponse(OperationResponse.SUCCEED, session_id)
-        self.data_source.get_balance.return_value = OperationResponse(OperationResponse.SUCCEED, start_balance)
+        self.auth_source.login.return_value = OperationResponse(
+            OperationResponse.SUCCEED, session_id
+        )
+        self.auth_source.logout.return_value = OperationResponse(
+            OperationResponse.SUCCEED, None
+        )
+        self.data_source.deposit.return_value = OperationResponse(
+            OperationResponse.NOT_LOGGED, None
+        )
+        self.auth_source.login.return_value = OperationResponse(
+            OperationResponse.SUCCEED, session_id
+        )
+        self.data_source.get_balance.return_value = OperationResponse(
+            OperationResponse.SUCCEED, start_balance
+        )
 
         # arrange_2
         client = Client(self.auth_source, self.data_source)
         a = client.login(correct_login, correct_password)
         client.logout(a)
@@ -207,47 +273,60 @@
 
         # act
         balance_after = Client.get_balance(a)
 
         # assert
-        assert start_balance == balance_after, "After not logged deposit balance was changed"
-
-    @pytest.mark.parametrize("exception_code", [
-        OperationResponse.NOT_LOGGED,
-        OperationResponse.CONNECTION_ERROR,
-        OperationResponse.UNDEFINED_ERROR,
-    ])
+        assert (
+            start_balance == balance_after
+        ), "After not logged deposit balance was changed"
+
+    @pytest.mark.parametrize(
+        "exception_code",
+        [
+            OperationResponse.NOT_LOGGED,
+            OperationResponse.CONNECTION_ERROR,
+            OperationResponse.UNDEFINED_ERROR,
+        ],
+    )
     def test_client_deposit_exceptions(self, exception_code):
         # arrange
         correct_login = "someLogin"
         correct_password = "somePassword"
         encoded_password = AccountManager.get_encoded_password(correct_password)
         session_id = 1
         delta_correct_deposit = 100.0
 
         # record
-        self.auth_source.login.return_value = OperationResponse(OperationResponse.SUCCEED, session_id)
+        self.auth_source.login.return_value = OperationResponse(
+            OperationResponse.SUCCEED, session_id
+        )
         self.data_source.deposit.return_value = OperationResponse(exception_code, None)
 
         # arrange_2
         client = Client(self.auth_source, self.data_source)
         a = client.login(correct_login, correct_password)
 
         # act
         with pytest.raises(OperationException) as excinfo:
-            Client.deposit(a, delta_correct_deposit), \
-                f"Exception not thrown for deposit after some server code({OperationResponse.code_to_error_message(exception_code)})"
+            Client.deposit(
+                a, delta_correct_deposit
+            ), f"Exception not thrown for deposit after some server code({OperationResponse.code_to_error_message(exception_code)})"
 
         exc = excinfo.value
         # assert
-        assert exception_code == exc.response.code, "Exception code is not relevant to server answer"
-
-    @pytest.mark.parametrize("exception_code", [
-        OperationResponse.NOT_LOGGED,
-        OperationResponse.CONNECTION_ERROR,
-        OperationResponse.UNDEFINED_ERROR,
-    ])
+        assert (
+            exception_code == exc.response.code
+        ), "Exception code is not relevant to server answer"
+
+    @pytest.mark.parametrize(
+        "exception_code",
+        [
+            OperationResponse.NOT_LOGGED,
+            OperationResponse.CONNECTION_ERROR,
+            OperationResponse.UNDEFINED_ERROR,
+        ],
+    )
     def test_client_deposit_exceptions_get_balance(self, exception_code):
         # arrange
         correct_login = "someLogin"
         correct_password = "somePassword"
         encoded_password = AccountManager.get_encoded_password(correct_password)
@@ -256,15 +335,19 @@
         delta_correct_deposit = 100.0
 
         # record
         self.auth_source.login.side_effect = [
             OperationResponse(OperationResponse.SUCCEED, session_id),
-            OperationResponse(OperationResponse.SUCCEED, session_id)
+            OperationResponse(OperationResponse.SUCCEED, session_id),
         ]
         self.data_source.deposit.return_value = OperationResponse(exception_code, None)
-        self.auth_source.logout.return_value = OperationResponse(OperationResponse.SUCCEED, session_id)
-        self.data_source.get_balance.return_value = OperationResponse(OperationResponse.SUCCEED, start_balance)
+        self.auth_source.logout.return_value = OperationResponse(
+            OperationResponse.SUCCEED, session_id
+        )
+        self.data_source.get_balance.return_value = OperationResponse(
+            OperationResponse.SUCCEED, start_balance
+        )
 
         # arrange_2
         client = Client(self.auth_source, self.data_source)
         a = client.login(correct_login, correct_password)
         client.logout(a)
@@ -276,24 +359,29 @@
 
         # act
         balance_after_deposit = Client.get_balance(a)
 
         # assert
-        assert start_balance == balance_after_deposit, "After unsucceed not logged deposit balance was changed"
+        assert (
+            start_balance == balance_after_deposit
+        ), "After unsucceed not logged deposit balance was changed"
 
     def test_withdraw_no_money(self):
         # arrange
         correct_login = "someLogin"
         correct_password = "somePassword"
         session_id = 1
         more_balance_withdraw = 100.0
         initial_balance = 50.0
 
         # record
-        self.auth_source.login.return_value = OperationResponse(OperationResponse.SUCCEED, session_id)
-        self.data_source.withdraw.return_value = OperationResponse(OperationResponse.NO_MONEY,
-                                                                     initial_balance)  # Предполагаем метод "withdrawal" вместо "withdraw"
+        self.auth_source.login.return_value = OperationResponse(
+            OperationResponse.SUCCEED, session_id
+        )
+        self.data_source.withdraw.return_value = OperationResponse(
+            OperationResponse.NO_MONEY, initial_balance
+        )  # Предполагаем метод "withdrawal" вместо "withdraw"
 
         # arrange_2
         client = Client(self.auth_source, self.data_source)
         account = client.login(correct_login, correct_password)
 
@@ -301,171 +389,225 @@
         with pytest.raises(OperationException) as excinfo:
             Client.withdraw(account, more_balance_withdraw)
         exception = excinfo.value
 
         # assert
-        assert exception.response is not None, "Response is null for no-money call of withdraw"
-        assert exception.response.code == OperationResponse.NO_MONEY, "Return code is not NO MONEY for no-money call of withdraw"
-        assert exception.response.body == initial_balance, "Response body does not contain initial balance for no-money call of withdraw"
+        assert (
+            exception.response is not None
+        ), "Response is null for no-money call of withdraw"
+        assert (
+            exception.response.code == OperationResponse.NO_MONEY
+        ), "Return code is not NO MONEY for no-money call of withdraw"
+        assert (
+            exception.response.body == initial_balance
+        ), "Response body does not contain initial balance for no-money call of withdraw"
 
     def test_withdraw_successful(self):
         # arrange
         correct_login = "someLogin"
         correct_password = "somePassword"
         session_id = 1
         deposit_amount = 500.0
         withdraw_amount = 200.0
 
         # record
-        self.auth_source.login.return_value = OperationResponse(OperationResponse.SUCCEED, session_id)
-        self.data_source.deposit.return_value = OperationResponse(OperationResponse.SUCCEED, deposit_amount)
-        self.data_source.withdraw.return_value = OperationResponse(OperationResponse.SUCCEED,
-                                                                   deposit_amount - withdraw_amount)
+        self.auth_source.login.return_value = OperationResponse(
+            OperationResponse.SUCCEED, session_id
+        )
+        self.data_source.deposit.return_value = OperationResponse(
+            OperationResponse.SUCCEED, deposit_amount
+        )
+        self.data_source.withdraw.return_value = OperationResponse(
+            OperationResponse.SUCCEED, deposit_amount - withdraw_amount
+        )
 
         # arrange_2
         client = Client(self.auth_source, self.data_source)
         account = client.login(correct_login, correct_password)
         Client.deposit(account, deposit_amount)
 
         # act
         actual_balance = Client.withdraw(account, withdraw_amount)
 
         # assert
-        assert actual_balance == deposit_amount - withdraw_amount, "Incorrect balance after successful withdraw"
+        assert (
+            actual_balance == deposit_amount - withdraw_amount
+        ), "Incorrect balance after successful withdraw"
 
     def test_withdraw_correct_balance_success(self):
-        #arrange
+        # arrange
         correct_login = "someLogin"
         correct_password = "somePassword"
         encoded_password = AccountManager.get_encoded_password(
-            correct_password)  # Замените на актуальную реализацию получения хеша пароля
+            correct_password
+        )  # Замените на актуальную реализацию получения хеша пароля
         session_id = 1
         start_balance = 0.0
         delta_withdraw = 100.0
         delta_deposit = 100.0
 
-        #record
-        self.auth_source.login.return_value = OperationResponse(OperationResponse.SUCCEED, session_id)
-        self.data_source.deposit.return_value = OperationResponse(OperationResponse.SUCCEED, delta_deposit)
-        self.data_source.withdraw.return_value = OperationResponse(OperationResponse.SUCCEED,
-                                                                   delta_deposit - delta_withdraw)
-        self.data_source.get_balance.return_value = OperationResponse(OperationResponse.SUCCEED,
-                                                                     delta_deposit - delta_withdraw)
-
-        #arrange_2
+        # record
+        self.auth_source.login.return_value = OperationResponse(
+            OperationResponse.SUCCEED, session_id
+        )
+        self.data_source.deposit.return_value = OperationResponse(
+            OperationResponse.SUCCEED, delta_deposit
+        )
+        self.data_source.withdraw.return_value = OperationResponse(
+            OperationResponse.SUCCEED, delta_deposit - delta_withdraw
+        )
+        self.data_source.get_balance.return_value = OperationResponse(
+            OperationResponse.SUCCEED, delta_deposit - delta_withdraw
+        )
+
+        # arrange_2
         client = Client(self.auth_source, self.data_source)
         account = client.login(correct_login, correct_password)
         Client.deposit(account, delta_deposit)
         Client.withdraw(account, delta_withdraw)
 
-        #act
+        # act
         ret_balance = Client.get_balance(account)
 
-        #assert (сохранён оригинальный assert-текст)
+        # assert (сохранён оригинальный assert-текст)
         assert ret_balance == (
-                    delta_deposit - delta_withdraw), "getBalance after correct withdraw not equal to expected one"
+            delta_deposit - delta_withdraw
+        ), "getBalance after correct withdraw not equal to expected one"
 
     def test_withdraw_not_logged_exception(self):
-        #arrange
+        # arrange
         correct_login = "someLogin"
         correct_password = "somePassword"
         encoded_password = AccountManager.get_encoded_password(correct_password)
         session_id = 1
         delta_withdraw = 100.0
 
-        #record
-        self.auth_source.login.return_value = OperationResponse(OperationResponse.SUCCEED, session_id)
-        self.auth_source.logout.return_value = OperationResponse(OperationResponse.SUCCEED, None)
-        self.data_source.withdraw.return_value = OperationResponse(OperationResponse.NOT_LOGGED, None)
-
-        #arrange_2
+        # record
+        self.auth_source.login.return_value = OperationResponse(
+            OperationResponse.SUCCEED, session_id
+        )
+        self.auth_source.logout.return_value = OperationResponse(
+            OperationResponse.SUCCEED, None
+        )
+        self.data_source.withdraw.return_value = OperationResponse(
+            OperationResponse.NOT_LOGGED, None
+        )
+
+        # arrange_2
         client = Client(self.auth_source, self.data_source)
         account = client.login(correct_login, correct_password)
         client.logout(account)
 
-        #act
+        # act
         with pytest.raises(OperationException) as excinfo:
-            Client.withdraw(account, delta_withdraw), \
-                f"Exception not thrown for withdraw after some server code({OperationResponse.code_to_error_message(OperationResponse.NOT_LOGGED)})"
+            Client.withdraw(
+                account, delta_withdraw
+            ), f"Exception not thrown for withdraw after some server code({OperationResponse.code_to_error_message(OperationResponse.NOT_LOGGED)})"
         exc = excinfo.value
 
-        #assert
-        assert exc.response is not None, "Exception responce is null after exception(\"+OperationResponse.codeToErrorMessage(OperationResponse.NOT_LOGGED)+\") for withdraw"
-        assert exc.response.code == OperationResponse.NOT_LOGGED, \
-            "Exception code is not relevant to server answer after exception(\"+OperationResponse.codeToErrorMessage(OperationResponse.NOT_LOGGED)+\") for withdraw"
+        # assert
+        assert (
+            exc.response is not None
+        ), 'Exception responce is null after exception("+OperationResponse.codeToErrorMessage(OperationResponse.NOT_LOGGED)+") for withdraw'
+        assert (
+            exc.response.code == OperationResponse.NOT_LOGGED
+        ), 'Exception code is not relevant to server answer after exception("+OperationResponse.codeToErrorMessage(OperationResponse.NOT_LOGGED)+") for withdraw'
 
     def test_withdraw_not_logged_get_balance(self):
-        #arrange
+        # arrange
         correct_login = "someLogin"
         correct_password = "somePassword"
         encoded_password = AccountManager.get_encoded_password(correct_password)
         session_id = 1
         start_balance = 0.0
         delta_withdraw = 100.0
 
-        #record
-        self.auth_source.login.return_value = OperationResponse(OperationResponse.SUCCEED, session_id)
-        self.auth_source.logout.return_value = OperationResponse(OperationResponse.SUCCEED, None)
-        self.data_source.withdraw.return_value = OperationResponse(OperationResponse.NOT_LOGGED, None)
-        self.auth_source.login.return_value = OperationResponse(OperationResponse.SUCCEED, session_id)
-        self.data_source.get_balance.return_value = OperationResponse(OperationResponse.SUCCEED, start_balance)
-
-        #arrange_2
+        # record
+        self.auth_source.login.return_value = OperationResponse(
+            OperationResponse.SUCCEED, session_id
+        )
+        self.auth_source.logout.return_value = OperationResponse(
+            OperationResponse.SUCCEED, None
+        )
+        self.data_source.withdraw.return_value = OperationResponse(
+            OperationResponse.NOT_LOGGED, None
+        )
+        self.auth_source.login.return_value = OperationResponse(
+            OperationResponse.SUCCEED, session_id
+        )
+        self.data_source.get_balance.return_value = OperationResponse(
+            OperationResponse.SUCCEED, start_balance
+        )
+
+        # arrange_2
         client = Client(self.auth_source, self.data_source)
         account = client.login(correct_login, correct_password)
         client.logout(account)
         try:
             Client.withdraw(account, delta_withdraw)
         except OperationException as _:
             pass
         new_account = client.login(correct_login, correct_password)
 
-        #act
+        # act
         balance_after = Client.get_balance(new_account)
 
-        #assert
-        assert balance_after == start_balance, "After not logged withdraw balance was changed"
-
-    @pytest.mark.parametrize("exception_code", [
-        OperationResponse.NOT_LOGGED,
-        OperationResponse.CONNECTION_ERROR,
-        OperationResponse.UNDEFINED_ERROR,
-    ])
+        # assert
+        assert (
+            balance_after == start_balance
+        ), "After not logged withdraw balance was changed"
+
+    @pytest.mark.parametrize(
+        "exception_code",
+        [
+            OperationResponse.NOT_LOGGED,
+            OperationResponse.CONNECTION_ERROR,
+            OperationResponse.UNDEFINED_ERROR,
+        ],
+    )
     def test_client_withdraw_exceptions(self, exception_code):
         # arrange
         correct_login = "someLogin"
         correct_password = "somePassword"
         encoded_password = AccountManager.get_encoded_password(correct_password)
         session_id = 1
         start_balance = 0.0
         delta_correct_withdraw = 100.0
 
         # record
-        self.auth_source.login.return_value = OperationResponse(OperationResponse.SUCCEED, session_id)
+        self.auth_source.login.return_value = OperationResponse(
+            OperationResponse.SUCCEED, session_id
+        )
         self.data_source.withdraw.return_value = OperationResponse(exception_code, None)
 
         # arrange_2
         client = Client(self.auth_source, self.data_source)
         a = client.login(correct_login, correct_password)
 
         # act
         with pytest.raises(OperationException) as excinfo:
-            Client.withdraw(a, delta_correct_withdraw), \
-                f"Exception not thrown for deposit after some server code({OperationResponse.code_to_error_message(exception_code)})"
+            Client.withdraw(
+                a, delta_correct_withdraw
+            ), f"Exception not thrown for deposit after some server code({OperationResponse.code_to_error_message(exception_code)})"
         exc = excinfo.value
 
         # assert
-        assert exc.response is not None, \
-            f"Exception response is null for withdraw after server code({OperationResponse.code_to_error_message(exception_code)})"
-        assert exc.response.code == exception_code, \
-            f"Exception code is not relevant to server answer for withdraw after server code({OperationResponse.code_to_error_message(exception_code)})"
-
-    @pytest.mark.parametrize("exception_code", [
-        OperationResponse.NOT_LOGGED,
-        OperationResponse.CONNECTION_ERROR,
-        OperationResponse.UNDEFINED_ERROR
-    ])
+        assert (
+            exc.response is not None
+        ), f"Exception response is null for withdraw after server code({OperationResponse.code_to_error_message(exception_code)})"
+        assert (
+            exc.response.code == exception_code
+        ), f"Exception code is not relevant to server answer for withdraw after server code({OperationResponse.code_to_error_message(exception_code)})"
+
+    @pytest.mark.parametrize(
+        "exception_code",
+        [
+            OperationResponse.NOT_LOGGED,
+            OperationResponse.CONNECTION_ERROR,
+            OperationResponse.UNDEFINED_ERROR,
+        ],
+    )
     def test_client_withdraw_exceptions_get_balance(self, exception_code):
         # arrange
         correct_login = "someLogin"
         correct_password = "somePassword"
         encoded_password = AccountManager.get_encoded_password(correct_password)
@@ -474,15 +616,19 @@
         delta_correct_withdraw = 100.0
 
         # record
         self.auth_source.login.side_effect = [
             OperationResponse(OperationResponse.SUCCEED, session_id),
-            OperationResponse(OperationResponse.SUCCEED, session_id)
+            OperationResponse(OperationResponse.SUCCEED, session_id),
         ]
-        self.auth_source.logout.return_value = OperationResponse(OperationResponse.SUCCEED, session_id)
+        self.auth_source.logout.return_value = OperationResponse(
+            OperationResponse.SUCCEED, session_id
+        )
         self.data_source.withdraw.return_value = OperationResponse(exception_code, None)
-        self.data_source.get_balance.return_value = OperationResponse(OperationResponse.SUCCEED, start_balance)
+        self.data_source.get_balance.return_value = OperationResponse(
+            OperationResponse.SUCCEED, start_balance
+        )
 
         # Arrange_2
         client = Client(self.auth_source, self.data_source)
         a = client.login(correct_login, correct_password)
         client.logout(a)
@@ -494,7 +640,8 @@
 
         # act
         balance_after_withdraw = Client.get_balance(a)
 
         # assert
-        assert balance_after_withdraw == start_balance, \
-            "After not logged withdraw the balance was changed"
+        assert (
+            balance_after_withdraw == start_balance
+        ), "After not logged withdraw the balance was changed"
would reformat <ПРОЕКТ>/tests/ru/hse/client/TestServerlessClientIntegrationData.py

Oh no! 💥 💔 💥
12 files would be reformatted, 3 files would be left unchanged, 1 file would fail to reformat.
````

</details>

## Остальные сохранённые выводы до и после

<details>
<summary>Black до исправлений: диагностика и итог</summary>

````text
would reformat <ПРОЕКТ>/src/ru/hse/Account.py
would reformat <ПРОЕКТ>/src/ru/hse/IAccountDataSource.py
would reformat <ПРОЕКТ>/src/ru/hse/IAuthorizationSource.py
would reformat <ПРОЕКТ>/src/ru/hse/OperationException.py
would reformat <ПРОЕКТ>/src/ru/hse/OperationResponse.py
error: cannot format <ПРОЕКТ>/src/ru/hse/client/AccountManager.py: cannot use --safe with this file; failed to parse source file AST: unindent does not match any outer indentation level (<unknown>, line 117)
would reformat <ПРОЕКТ>/src/ru/hse/client/ApiClient.py
would reformat <ПРОЕКТ>/src/ru/hse/client/Client.py
would reformat <ПРОЕКТ>/tests/ru/hse/client/TestServerClientSystem.py
would reformat <ПРОЕКТ>/tests/ru/hse/client/TestServerlessAccountManagerAuth.py
would reformat <ПРОЕКТ>/tests/ru/hse/client/TestServerlessAccountModuleData.py
would reformat <ПРОЕКТ>/tests/ru/hse/client/TestServerlessClientIntegrationAuth.py
would reformat <ПРОЕКТ>/tests/ru/hse/client/TestServerlessClientIntegrationData.py
12 files would be reformatted, 3 files would be left unchanged, 1 file would fail to reformat.
````

</details>

<details>
<summary>Flake8 до исправлений: полный вывод</summary>

````text
$ flake8 src --extend-ignore=CCR001
Код возврата: 1
src/ru/hse/Account.py:1:1: F401 'string' imported but unused
src/ru/hse/Account.py:15:13: F821 undefined name 'random'
src/ru/hse/Account.py:31:80: E501 line too long (81 > 79 characters)
src/ru/hse/Account.py:40:80: E501 line too long (83 > 79 characters)
src/ru/hse/Account.py:45:80: E501 line too long (82 > 79 characters)
src/ru/hse/Account.py:47:80: E501 line too long (80 > 79 characters)
src/ru/hse/Account.py:55:80: E501 line too long (80 > 79 characters)
src/ru/hse/Account.py:65:80: E501 line too long (82 > 79 characters)
src/ru/hse/Account.py:67:80: E501 line too long (80 > 79 characters)
src/ru/hse/Account.py:86:80: E501 line too long (82 > 79 characters)
src/ru/hse/Account.py:88:80: E501 line too long (80 > 79 characters)
src/ru/hse/Account.py:91:37: W292 no newline at end of file
src/ru/hse/IAccountDataSource.py:8:80: E501 line too long (86 > 79 characters)
src/ru/hse/IAccountDataSource.py:12:80: E501 line too long (85 > 79 characters)
src/ru/hse/IAccountDataSource.py:17:13: W292 no newline at end of file
src/ru/hse/IAuthorizationSource.py:21:13: W292 no newline at end of file
src/ru/hse/OperationException.py:9:34: W292 no newline at end of file
src/ru/hse/OperationResponse.py:3:1: F401 'typing.Optional' imported but unused
src/ru/hse/OperationResponse.py:3:1: F401 'typing.Union' imported but unused
src/ru/hse/OperationResponse.py:5:1: F401 'javaobj' imported but unused
src/ru/hse/OperationResponse.py:9:1: F401 'javaobj.v2.transformers.JavaInt' imported but unused
src/ru/hse/OperationResponse.py:67:80: E501 line too long (93 > 79 characters)
src/ru/hse/OperationResponse.py:69:80: E501 line too long (86 > 79 characters)
src/ru/hse/OperationResponse.py:69:82: E203 whitespace before ':'
src/ru/hse/OperationResponse.py:87:80: E501 line too long (81 > 79 characters)
src/ru/hse/OperationResponse.py:130:1: E305 expected 2 blank lines after class or function definition, found 1
src/ru/hse/OperationResponse.py:130:80: E501 line too long (102 > 79 characters)
src/ru/hse/OperationResponse.py:131:80: E501 line too long (125 > 79 characters)
src/ru/hse/OperationResponse.py:132:80: E501 line too long (103 > 79 characters)
src/ru/hse/OperationResponse.py:133:80: E501 line too long (93 > 79 characters)
src/ru/hse/OperationResponse.py:134:80: E501 line too long (107 > 79 characters)
src/ru/hse/OperationResponse.py:135:80: E501 line too long (87 > 79 characters)
src/ru/hse/OperationResponse.py:136:80: E501 line too long (89 > 79 characters)
src/ru/hse/OperationResponse.py:137:80: E501 line too long (101 > 79 characters)
src/ru/hse/OperationResponse.py:138:80: E501 line too long (107 > 79 characters)
src/ru/hse/OperationResponse.py:139:80: E501 line too long (100 > 79 characters)
src/ru/hse/OperationResponse.py:140:80: E501 line too long (105 > 79 characters)
src/ru/hse/OperationResponse.py:140:106: W292 no newline at end of file
src/ru/hse/client/AccountManager.py:1:1: F401 'atexit' imported but unused
src/ru/hse/client/AccountManager.py:2:1: F401 'threading' imported but unused
src/ru/hse/client/AccountManager.py:4:1: F401 'collections' imported but unused
src/ru/hse/client/AccountManager.py:5:1: F401 'typing.Dict' imported but unused
src/ru/hse/client/AccountManager.py:14:1: F811 redefinition of unused 'Lock' from line 3
src/ru/hse/client/AccountManager.py:19:80: E501 line too long (93 > 79 characters)
src/ru/hse/client/AccountManager.py:32:80: E501 line too long (87 > 79 characters)
src/ru/hse/client/AccountManager.py:34:80: E501 line too long (97 > 79 characters)
src/ru/hse/client/AccountManager.py:36:80: E501 line too long (93 > 79 characters)
src/ru/hse/client/AccountManager.py:42:80: E501 line too long (112 > 79 characters)
src/ru/hse/client/AccountManager.py:48:80: E501 line too long (120 > 79 characters)
src/ru/hse/client/AccountManager.py:65:80: E501 line too long (115 > 79 characters)
src/ru/hse/client/AccountManager.py:70:80: E501 line too long (112 > 79 characters)
src/ru/hse/client/AccountManager.py:76:80: E501 line too long (153 > 79 characters)
src/ru/hse/client/AccountManager.py:88:59: E225 missing whitespace around operator
src/ru/hse/client/AccountManager.py:94:80: E501 line too long (115 > 79 characters)
src/ru/hse/client/AccountManager.py:102:80: E501 line too long (82 > 79 characters)
src/ru/hse/client/AccountManager.py:106:80: E501 line too long (86 > 79 characters)
src/ru/hse/client/AccountManager.py:114:80: E501 line too long (102 > 79 characters)
src/ru/hse/client/AccountManager.py:115:80: E501 line too long (90 > 79 characters)
src/ru/hse/client/AccountManager.py:126:80: E501 line too long (86 > 79 characters)
src/ru/hse/client/AccountManager.py:135:80: E501 line too long (102 > 79 characters)
src/ru/hse/client/AccountManager.py:136:80: E501 line too long (90 > 79 characters)
src/ru/hse/client/AccountManager.py:142:80: E501 line too long (98 > 79 characters)
src/ru/hse/client/AccountManager.py:151:80: E501 line too long (98 > 79 characters)
src/ru/hse/client/AccountManager.py:155:80: E501 line too long (112 > 79 characters)
src/ru/hse/client/AccountManager.py:159:80: E501 line too long (109 > 79 characters)
src/ru/hse/client/AccountManager.py:174:80: E501 line too long (121 > 79 characters)
src/ru/hse/client/AccountManager.py:183:80: E501 line too long (84 > 79 characters)
src/ru/hse/client/ApiClient.py:1:1: F401 'contextlib.closing' imported but unused
src/ru/hse/client/ApiClient.py:2:1: F401 'urllib.parse.urlencode' imported but unused
src/ru/hse/client/ApiClient.py:16:80: E501 line too long (86 > 79 characters)
src/ru/hse/client/ApiClient.py:17:80: E501 line too long (84 > 79 characters)
src/ru/hse/client/ApiClient.py:31:16: F821 undefined name 'timeout'
src/ru/hse/client/ApiClient.py:36:80: E501 line too long (81 > 79 characters)
src/ru/hse/client/ApiClient.py:41:5: E303 too many blank lines (2)
src/ru/hse/client/ApiClient.py:58:80: E501 line too long (81 > 79 characters)
src/ru/hse/client/ApiClient.py:69:80: E501 line too long (111 > 79 characters)
src/ru/hse/client/ApiClient.py:73:80: E501 line too long (81 > 79 characters)
src/ru/hse/client/ApiClient.py:89:80: E501 line too long (81 > 79 characters)
src/ru/hse/client/ApiClient.py:95:1: W293 blank line contains whitespace
src/ru/hse/client/ApiClient.py:114:80: E501 line too long (81 > 79 characters)
src/ru/hse/client/ApiClient.py:134:80: E501 line too long (81 > 79 characters)
src/ru/hse/client/ApiClient.py:136:80: W292 no newline at end of file
src/ru/hse/client/Client.py:11:80: E501 line too long (83 > 79 characters)
src/ru/hse/client/Client.py:103:28: W292 no newline at end of file
````

</details>

<details>
<summary>Когнитивная сложность до исправлений: полный вывод</summary>

````text
$ flake8 src --select=CCR001 --max-cognitive-complexity=7
Код возврата: 1
src/ru/hse/Account.py:25:5: CCR001 Cognitive complexity is too high (11 > 7)
src/ru/hse/Account.py:49:5: CCR001 Cognitive complexity is too high (8 > 7)
src/ru/hse/Account.py:69:5: CCR001 Cognitive complexity is too high (9 > 7)
src/ru/hse/OperationResponse.py:56:5: CCR001 Cognitive complexity is too high (8 > 7)
````

</details>

<details>
<summary>Pyrefly до исправлений: полный вывод</summary>

````text
$ pyrefly check
Код возврата: 1
 INFO Checking project configured at `<ПРОЕКТ>/pyrefly.toml`
ERROR Could not find name `random` [unknown-name]
  --> src/ru/hse/Account.py:15:13
   |
15 |         r = random.Random(hash(login))
   |             ^^^^^^
ERROR Cannot set item in `list[None]` [unsupported-operation]
  --> src/ru/hse/Account.py:17:13
   |
17 |             self._private_key[i] = f"{r.getrandbits(64)} {r.random()}"
   |             ^^^^^^^^^^^^^^^^^^^^
  No matching overload found for function `list.__setitem__` called with arguments: (int, str)
  Possible overloads:
    (key: SupportsIndex, value: None, /) -> None [closest match]
    (key: slice[SupportsIndex | None, SupportsIndex | None, SupportsIndex | None], value: Iterable[None], /) -> None
  Argument `str` is not assignable to parameter `value` with type `None` in function `list.__setitem__`
ERROR Expected a callable, got `str` [not-callable]
   --> src/ru/hse/OperationResponse.py:103:20
    |
103 |             return sb()
    |                    ^^
ERROR Instance method `helper_function` must accept the instance as its first positional parameter [bad-function-definition]
   --> src/ru/hse/OperationResponse.py:114:9
    |
114 |     def helper_function():
    |         ^^^^^^^^^^^^^^^
ERROR Argument `str | None` is not assignable to parameter `password` with type `str` in function `AccountManager.call_register` [bad-argument-type]
  --> src/ru/hse/client/AccountManager.py:52:50
   |
52 |             response = self.call_register(login, hashed)
   |                                                  ^^^^^^
  The declared type does not allow `None`. Consider narrowing the value with an `is not None` check.
ERROR Expected 1 positional argument, got 2 in function `ru.hse.OperationException.OperationException.__init__` [bad-argument-count]
  --> src/ru/hse/client/AccountManager.py:65:106
   |
65 |                         self.register_exception(OperationException(OperationResponse.INCORRECT_RESPONSE, response))
   |                                                                                                          ^^^^^^^^
ERROR Argument `str | None` is not assignable to parameter `password` with type `str` in function `AccountManager.call_login` [bad-argument-type]
  --> src/ru/hse/client/AccountManager.py:80:47
   |
80 |             response = self.call_login(login, hashed)
   |                                               ^^^^^^
  The declared type does not allow `None`. Consider narrowing the value with an `is not None` check.
ERROR Expected 1 positional argument, got 2 in function `ru.hse.OperationException.OperationException.__init__` [bad-argument-count]
  --> src/ru/hse/client/AccountManager.py:94:106
   |
94 |                         self.register_exception(OperationException(OperationResponse.INCORRECT_RESPONSE, response))
   |                                                                                                          ^^^^^^^^
ERROR Argument `Unknown | None` is not assignable to parameter `active_session` with type `int` in function `ru.hse.IAuthorizationSource.IAuthorizationSource.logout` [bad-argument-type]
   --> src/ru/hse/client/AccountManager.py:142:70
    |
142 |         response = self.server_auth_data.logout(account.get_login(), account.get_active_session())
    |                                                                      ^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  The declared type does not allow `None`. Consider narrowing the value with an `is not None` check.
ERROR Missing argument `resp` in function `ru.hse.OperationException.OperationException.__init__` [missing-argument]
   --> src/ru/hse/client/AccountManager.py:174:63
    |
174 |                     self.register_exception(OperationException(code=OperationResponse.INCORRECT_RESPONSE, body=response))
    |                                                               ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
ERROR Unexpected keyword argument `code` in function `ru.hse.OperationException.OperationException.__init__` [unexpected-keyword]
   --> src/ru/hse/client/AccountManager.py:174:64
    |
174 |                     self.register_exception(OperationException(code=OperationResponse.INCORRECT_RESPONSE, body=response))
    |                                                                ^^^^
ERROR Unexpected keyword argument `body` in function `ru.hse.OperationException.OperationException.__init__` [unexpected-keyword]
   --> src/ru/hse/client/AccountManager.py:174:107
    |
174 |                     self.register_exception(OperationException(code=OperationResponse.INCORRECT_RESPONSE, body=response))
    |                                                                                                           ^^^^
 WARN Cannot find type stubs for module `requests` [untyped-import]
 --> src/ru/hse/client/ApiClient.py:5:8
  |
5 | import requests
  |        ^^^^^^^^
  Hint: install the `types-requests` package
ERROR Could not find name `timeout` [unknown-name]
  --> src/ru/hse/client/ApiClient.py:31:16
   |
31 |             if timeout == -999:
   |                ^^^^^^^
ERROR Argument `Literal['5']` is not assignable to parameter `seconds` with type `SupportsIndex | float` in function `time.sleep` [bad-argument-type]
  --> src/ru/hse/client/ApiClient.py:33:28
   |
33 |                 time.sleep("5")
   |                            ^^^
  Protocol `SupportsIndex` requires attribute `__index__`
ERROR Class member `ApiClient.deposit` overrides parent class `IAccountDataSource` in an inconsistent manner [bad-override-param-name]
  --> src/ru/hse/client/ApiClient.py:41:9
   |
41 |     def deposit(self, login, session, amount):
   |         ^^^^^^^
  Got parameter name `amount`, expected `balance`
ERROR Cannot index into `Collection[OperationException]` [bad-index]
  --> src/ru/hse/client/Client.py:23:19
   |
23 |             exs = self.account_manager.get_exceptions()[size:]
   |                   ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  Object of class `Collection` has no attribute `__getitem__`
ERROR Cannot index into `Collection[OperationException]` [bad-index]
  --> src/ru/hse/client/Client.py:40:19
   |
40 |             exs = self.account_manager.get_exceptions()[size:]
   |                   ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  Object of class `Collection` has no attribute `__getitem__`
ERROR Cannot index into `Collection[OperationException]` [bad-index]
  --> src/ru/hse/client/Client.py:58:19
   |
58 |             exs = self.account_manager.get_exceptions()[size:]
   |                   ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  Object of class `Collection` has no attribute `__getitem__`
 INFO 18 errors (1 warning)
````

</details>

<details>
<summary>Vulture для src до исправлений: полный вывод</summary>

````text
$ vulture src
Код возврата: 3
src/ru/hse/Account.py:60: unreachable code after 'return' (100% confidence)
src/ru/hse/client/AccountManager.py:1: unused import 'atexit' (90% confidence)
src/ru/hse/client/AccountManager.py:5: unused import 'Dict' (90% confidence)
src/ru/hse/client/ApiClient.py:1: unused import 'closing' (90% confidence)
src/ru/hse/client/ApiClient.py:2: unused import 'urlencode' (90% confidence)
src/ru/hse/client/ApiClient.py:93: unused method 'ping_server' (60% confidence)
src/ru/hse/client/ApiClient.py:96: unused method 'ping' (60% confidence)
src/ru/hse/client/ApiClient.py:96: unused variable 'retry_count' (100% confidence)
src/ru/hse/client/Client.py:7: unused class 'Client' (60% confidence)
src/ru/hse/client/Client.py:16: unused method 'get_account_manager' (60% confidence)
src/ru/hse/IAuthorizationSource.py:19: unused method 'ping' (60% confidence)
src/ru/hse/IAuthorizationSource.py:20: unused variable 'retry_count' (100% confidence)
src/ru/hse/OperationResponse.py:3: unused import 'Union' (90% confidence)
src/ru/hse/OperationResponse.py:5: unused import 'javaobj' (90% confidence)
src/ru/hse/OperationResponse.py:9: unused import 'JavaInt' (90% confidence)
src/ru/hse/OperationResponse.py:28: unused variable 'ACCOUNT_MANAGER_RESPONSE' (60% confidence)
src/ru/hse/OperationResponse.py:29: unused variable 'NO_USER_INCORRECT_PASSWORD_RESPONSE' (60% confidence)
src/ru/hse/OperationResponse.py:30: unused variable 'UNDEFINED_ERROR_RESPONSE' (60% confidence)
src/ru/hse/OperationResponse.py:33: unused variable 'SUCCEED_RESPONSE' (60% confidence)
src/ru/hse/OperationResponse.py:34: unused variable 'NO_MONEY_RESPONSE' (60% confidence)
src/ru/hse/OperationResponse.py:35: unused variable 'ENCODING_ERROR_RESPONSE' (60% confidence)
src/ru/hse/OperationResponse.py:36: unused variable 'ALREADY_INITIATED_RESPONSE' (60% confidence)
src/ru/hse/OperationResponse.py:37: unused variable 'NULL_ARGUMENT_EXCEPTION' (60% confidence)
src/ru/hse/OperationResponse.py:70: unsatisfiable 'if' condition (100% confidence)
src/ru/hse/OperationResponse.py:114: unused function 'helper_function' (60% confidence)
src/ru/hse/OperationResponse.py:117: unreachable code after 'return' (100% confidence)
src/ru/hse/OperationResponse.py:130: unused attribute 'ACCOUNT_MANAGER_RESPONSE' (60% confidence)
src/ru/hse/OperationResponse.py:131: unused attribute 'NO_USER_INCORRECT_PASSWORD_RESPONSE' (60% confidence)
src/ru/hse/OperationResponse.py:132: unused attribute 'UNDEFINED_ERROR_RESPONSE' (60% confidence)
src/ru/hse/OperationResponse.py:135: unused attribute 'SUCCEED_RESPONSE' (60% confidence)
src/ru/hse/OperationResponse.py:136: unused attribute 'NO_MONEY_RESPONSE' (60% confidence)
src/ru/hse/OperationResponse.py:137: unused attribute 'ENCODING_ERROR_RESPONSE' (60% confidence)
src/ru/hse/OperationResponse.py:138: unused attribute 'ALREADY_INITIATED_RESPONSE' (60% confidence)
src/ru/hse/OperationResponse.py:139: unused attribute 'NULL_ARGUMENT_EXCEPTION' (60% confidence)
````

</details>

<details>
<summary>Bandit для src до исправлений: полный вывод</summary>

````text
$ bandit -r src
Код возврата: 1
[main]	INFO	profile include tests: None
[main]	INFO	profile exclude tests: None
[main]	INFO	cli include tests: None
[main]	INFO	cli exclude tests: None
[main]	INFO	running on Python 3.12.14
Run started:2026-12-05 14:34:15.553501+00:00

Test results:
>> Issue: [B311:blacklist] Standard pseudo-random generators are not suitable for security/cryptographic purposes.
   Severity: Low   Confidence: High
   CWE: CWE-330 (https://cwe.mitre.org/data/definitions/330.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/blacklists/blacklist_calls.html#b311-random
   Location: src/ru/hse/Account.py:15:12
14	
15	        r = random.Random(hash(login))
16	        for i in range(len(self._private_key)):

--------------------------------------------------
>> Issue: [B403:blacklist] Consider possible security implications associated with pickle module.
   Severity: Low   Confidence: High
   CWE: CWE-502 (https://cwe.mitre.org/data/definitions/502.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/blacklists/blacklist_imports.html#b403-import-pickle
   Location: src/ru/hse/OperationResponse.py:2:0
1	import base64
2	import pickle
3	from typing import Any, Optional, Union

--------------------------------------------------
>> Issue: [B107:hardcoded_password_default] Possible hardcoded password: ''
   Severity: Low   Confidence: Medium
   CWE: CWE-259 (https://cwe.mitre.org/data/definitions/259.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b107_hardcoded_password_default.html
   Location: src/ru/hse/client/AccountManager.py:29:4
28	    @staticmethod
29	    def get_encoded_password(password: str = "") -> Optional[str]:
30	        return f"encoded_{password}" if password else None
31	

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: src/ru/hse/client/AccountManager.py:98:8
97	    def call_register(self, login: str, password: str) -> OperationResponse:
98	        assert self.server_auth_data is not None
99	        response = self.server_auth_data.register(login, password)

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: src/ru/hse/client/AccountManager.py:118:8
117	    def call_login(self, login: str, password: str) -> OperationResponse:
118	        assert self.server_auth_data is not None
119	        response = self.server_auth_data.login(login, password)

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: src/ru/hse/client/AccountManager.py:139:8
138	    def call_logout(self, account: Account) -> OperationResponse:
139	        assert self.server_auth_data is not None
140	        if not account.get_active_session():

--------------------------------------------------
>> Issue: [B404:blacklist] Consider possible security implications associated with the subprocess module.
   Severity: Low   Confidence: High
   CWE: CWE-78 (https://cwe.mitre.org/data/definitions/78.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/blacklists/blacklist_imports.html#b404-import-subprocess
   Location: src/ru/hse/client/ApiClient.py:4:0
3	
4	import subprocess
5	import requests

--------------------------------------------------
>> Issue: [B113:request_without_timeout] Call to requests without timeout
   Severity: Medium   Confidence: Low
   CWE: CWE-400 (https://cwe.mitre.org/data/definitions/400.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b113_request_without_timeout.html
   Location: src/ru/hse/client/ApiClient.py:25:23
24	        try:
25	            response = requests.post(
26	                f"{self.connection_uri}/account/withdraw",
27	                json=json_body,
28	                headers=headers
29	            )
30	            response.raise_for_status()

--------------------------------------------------
>> Issue: [B501:request_with_no_cert_validation] Call to requests with verify=False disabling SSL certificate checks, security issue.
   Severity: High   Confidence: High
   CWE: CWE-295 (https://cwe.mitre.org/data/definitions/295.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b501_request_with_no_cert_validation.html
   Location: src/ru/hse/client/ApiClient.py:53:23
52	                headers=headers,
53	                verify=False,
54	            )
55	            response.raise_for_status()
56	            return OperationResponse.from_string(response.text)
57	        except requests.ConnectionError as ce:
58	            return OperationResponse(OperationResponse.CONNECTION_ERROR, str(ce))
59	        except Exception as e:

--------------------------------------------------
>> Issue: [B113:request_without_timeout] Call to requests without timeout
   Severity: Medium   Confidence: Low
   CWE: CWE-400 (https://cwe.mitre.org/data/definitions/400.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b113_request_without_timeout.html
   Location: src/ru/hse/client/ApiClient.py:49:23
48	        try:
49	            response = requests.post(
50	                f"{self.connection_uri}/account/deposit",
51	                json=json_body,
52	                headers=headers,
53	                verify=False,
54	            )
55	            response.raise_for_status()

--------------------------------------------------
>> Issue: [B113:request_without_timeout] Call to requests without timeout
   Severity: Medium   Confidence: Low
   CWE: CWE-400 (https://cwe.mitre.org/data/definitions/400.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b113_request_without_timeout.html
   Location: src/ru/hse/client/ApiClient.py:69:23
68	        try:
69	            response = requests.post(f"{self.connection_uri}/account/balance", json=json_body, headers=headers)
70	            response.raise_for_status()

--------------------------------------------------
>> Issue: [B113:request_without_timeout] Call to requests without timeout
   Severity: Medium   Confidence: Low
   CWE: CWE-400 (https://cwe.mitre.org/data/definitions/400.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b113_request_without_timeout.html
   Location: src/ru/hse/client/ApiClient.py:81:23
80	        try:
81	            response = requests.post(
82	                f"{self.connection_uri}/register",
83	                json=data,
84	                headers=headers
85	            )
86	            response.raise_for_status()

--------------------------------------------------
>> Issue: [B602:subprocess_popen_with_shell_equals_true] subprocess call with shell=True identified, security issue.
   Severity: High   Confidence: High
   CWE: CWE-78 (https://cwe.mitre.org/data/definitions/78.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b602_subprocess_popen_with_shell_equals_true.html
   Location: src/ru/hse/client/ApiClient.py:94:15
93	    def ping_server(self, host: str):
94	        return subprocess.Popen(f"ping -1 {host}", shell=True)
95	    

--------------------------------------------------
>> Issue: [B602:subprocess_popen_with_shell_equals_true] subprocess call with shell=True identified, security issue.
   Severity: High   Confidence: High
   CWE: CWE-78 (https://cwe.mitre.org/data/definitions/78.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b602_subprocess_popen_with_shell_equals_true.html
   Location: src/ru/hse/client/ApiClient.py:97:15
96	    def ping(self, host: str, retry_count: int) -> bool:
97	        proc = subprocess.Popen(f"ping -c 1 {host}", shell=True)
98	        return proc.wait() == 0

--------------------------------------------------
>> Issue: [B113:request_without_timeout] Call to requests without timeout
   Severity: Medium   Confidence: Low
   CWE: CWE-400 (https://cwe.mitre.org/data/definitions/400.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b113_request_without_timeout.html
   Location: src/ru/hse/client/ApiClient.py:105:23
104	        try:
105	            response = requests.post(
106	                f"{self.connection_uri}/login",
107	                json=data,
108	                headers=headers
109	            )
110	

--------------------------------------------------
>> Issue: [B113:request_without_timeout] Call to requests without timeout
   Severity: Medium   Confidence: Low
   CWE: CWE-400 (https://cwe.mitre.org/data/definitions/400.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b113_request_without_timeout.html
   Location: src/ru/hse/client/ApiClient.py:125:23
124	        try:
125	            response = requests.post(
126	                f"{self.connection_uri}/account/logout",
127	                json=json_body,
128	                headers=headers
129	            )
130	

--------------------------------------------------

Code scanned:
	Total lines of code: 607
	Total lines skipped (#nosec): 0
	Total potential issues skipped due to specifically being disabled (e.g., #nosec BXXX): 0

Run metrics:
	Total issues (by severity):
		Undefined: 0
		Low: 7
		Medium: 6
		High: 3
	Total issues (by confidence):
		Undefined: 0
		Low: 6
		Medium: 1
		High: 9
Files skipped (0):
````

</details>

<details>
<summary>Vulture для tests до исправлений: полный вывод</summary>

````text
$ vulture tests
Код возврата: 3
tests/ru/hse/client/TestServerClientSystem.py:24: unused method 'server_for_tests' (60% confidence)
tests/ru/hse/client/TestServerlessAccountManagerAuth.py:21: unused variable 'encoded_password' (60% confidence)
tests/ru/hse/client/TestServerlessAccountManagerAuth.py:26: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessAccountManagerAuth.py:43: unused variable 'encodedIncorrect' (60% confidence)
tests/ru/hse/client/TestServerlessAccountManagerAuth.py:47: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessAccountManagerAuth.py:76: unused variable 'encodedIncorrect' (60% confidence)
tests/ru/hse/client/TestServerlessAccountManagerAuth.py:80: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessAccountManagerAuth.py:101: unused variable 'encodedIncorrect' (60% confidence)
tests/ru/hse/client/TestServerlessAccountManagerAuth.py:105: unused attribute 'side_effect' (60% confidence)
tests/ru/hse/client/TestServerlessAccountManagerAuth.py:133: unused variable 'encoded_password' (60% confidence)
tests/ru/hse/client/TestServerlessAccountManagerAuth.py:137: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessAccountManagerAuth.py:138: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessAccountManagerAuth.py:157: unused variable 'encoded_password' (60% confidence)
tests/ru/hse/client/TestServerlessAccountManagerAuth.py:161: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessAccountManagerAuth.py:162: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessAccountManagerAuth.py:185: unused variable 'encoded_password' (60% confidence)
tests/ru/hse/client/TestServerlessAccountManagerAuth.py:189: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessAccountManagerAuth.py:190: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessAccountManagerAuth.py:212: unused variable 'manager' (60% confidence)
tests/ru/hse/client/TestServerlessAccountManagerAuth.py:318: unused variable 'encoded_password' (60% confidence)
tests/ru/hse/client/TestServerlessAccountManagerAuth.py:324: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessAccountManagerAuth.py:325: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessAccountModuleData.py:38: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessAccountModuleData.py:69: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessAccountModuleData.py:109: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessAccountModuleData.py:136: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessAccountModuleData.py:137: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessAccountModuleData.py:169: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessAccountModuleData.py:218: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessAccountModuleData.py:249: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationAuth.py:23: unused variable 'encoded_password' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationAuth.py:27: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationAuth.py:48: unused variable 'encoded_password' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationAuth.py:52: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationAuth.py:68: unused variable 'encoded_password' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationAuth.py:72: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationAuth.py:73: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationAuth.py:74: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationAuth.py:92: unused variable 'encoded_password' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationAuth.py:96: unused attribute 'side_effect' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationAuth.py:118: unused variable 'encoded_password' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationAuth.py:122: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationAuth.py:123: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationAuth.py:144: unused variable 'encoded_password' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationAuth.py:148: unused attribute 'activeSession' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationAuth.py:165: unused variable 'encoded_password' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationAuth.py:169: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationAuth.py:170: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationAuth.py:190: unused variable 'encoded_password' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationAuth.py:194: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationAuth.py:195: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationAuth.py:214: unused variable 'encoded_password' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationAuth.py:218: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationAuth.py:219: unused attribute 'side_effect' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationData.py:22: unused variable 'encoded_password' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationData.py:27: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationData.py:28: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationData.py:44: unused variable 'encoded_password' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationData.py:49: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationData.py:50: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationData.py:51: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationData.py:78: unused variable 'encoded_password' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationData.py:83: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationData.py:84: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationData.py:107: unused variable 'encoded_password' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationData.py:112: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationData.py:113: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationData.py:129: unused variable 'encoded_password' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationData.py:134: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationData.py:135: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationData.py:136: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationData.py:153: unused variable 'encoded_password' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationData.py:159: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationData.py:160: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationData.py:161: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationData.py:184: unused variable 'encoded_password' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationData.py:190: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationData.py:191: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationData.py:192: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationData.py:193: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationData.py:194: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationData.py:223: unused variable 'encoded_password' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationData.py:228: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationData.py:229: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationData.py:253: unused variable 'encoded_password' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationData.py:259: unused attribute 'side_effect' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationData.py:263: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationData.py:264: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationData.py:265: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationData.py:292: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationData.py:293: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationData.py:319: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationData.py:320: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationData.py:321: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationData.py:339: unused variable 'encoded_password' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationData.py:347: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationData.py:348: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationData.py:349: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationData.py:351: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationData.py:371: unused variable 'encoded_password' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationData.py:376: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationData.py:377: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationData.py:378: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationData.py:400: unused variable 'encoded_password' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationData.py:406: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationData.py:407: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationData.py:408: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationData.py:409: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationData.py:410: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationData.py:437: unused variable 'encoded_password' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationData.py:443: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationData.py:444: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationData.py:471: unused variable 'encoded_password' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationData.py:477: unused attribute 'side_effect' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationData.py:481: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationData.py:482: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationData.py:483: unused attribute 'return_value' (60% confidence)
````

</details>

<details>
<summary>Вывод pytest до исправлений: сбор и пример ошибки</summary>

````text
E   IndentationError: unindent does not match any outer indentation level
=========================== short test summary info ============================
ERROR tests/ru/hse/client/TestServerClientSystem.py
ERROR tests/ru/hse/client/TestServerlessAccountManagerAuth.py
ERROR tests/ru/hse/client/TestServerlessClientIntegrationAuth.py
ERROR tests/ru/hse/client/TestServerlessClientIntegrationData.py
!!!!!!!!!!!!!!!!!!! Interrupted: 4 errors during collection !!!!!!!!!!!!!!!!!!!!
4 errors in 0.21s

$ pytest -q -p no:cacheprovider -k not TestServerClientSystem
Код возврата: 1
F..FFFF......FFFFFFFFFFFFFFFFFFF...FFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFF    [100%]
=================================== FAILURES ===================================
_____________ TestServerlessAccountManagerAuth.test_login_success ______________

self = <TestServerlessAccountManagerAuth.TestServerlessAccountManagerAuth object at 0x1088a4e30>

    def test_login_success(self):
        #arrange
        correct_login = "user"
        correct_password = "somePassword"
        encoded_password = AccountManager.get_encoded_password(
            correct_password)  # Предположим, что метод существует в классе или импортирован
        correct_session = 1
    
        #record
        self.auth_source.login.return_value = OperationResponse(OperationResponse.SUCCEED, correct_session)
    
        #arrange_2
        account_manager = AccountManager(self.auth_source, self.data_source)
    
        #act
>       account = account_manager.login(correct_login, correct_password)

tests/ru/hse/client/TestServerlessAccountManagerAuth.py:32: 
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ 
src/ru/hse/client/AccountManager.py:80: in login
    response = self.call_login(login, hashed)
src/ru/hse/client/AccountManager.py:123: in call_login
    account = Account(login)
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ 

self = <ru.hse.Account.Account object at 0x1087454f0>, login = 'user'

    def __init__(self, login):
        self.storage: "Optional[IAccountDataSource]" = None
        self.login = login
        self._private_key = [None] * 256
        self.active_session = None
    
>       r = random.Random(hash(login))
E       NameError: name 'random' is not defined. Did you forget to import 'random'

src/ru/hse/Account.py:15: NameError
...
58 failed, 11 passed, 2 deselected in 0.98s
````

</details>

<details>
<summary>Вывод всех проверок после исправлений</summary>

# Результаты проверок

## 1. Black

Команда: `black --check --diff src tests vulture_whitelist.py vulture_tests_whitelist.py `

```text
All done! ✨ 🍰 ✨
20 files would be left unchanged.

```

Код завершения: 0

## 2. Flake8

Команда: `flake8 src --extend-ignore=CCR001 `

```text

```

Код завершения: 0

## 3. Когнитивная сложность

Команда: `flake8 src --select=CCR001 --max-cognitive-complexity=7 `

```text

```

Код завершения: 0

## 4. Pyrefly

Команда: `pyrefly check --python-interpreter-path <PYTHON> `

```text
 INFO Checking project configured at `<ПРОЕКТ>/pyrefly.toml`
 INFO 0 errors

```

Код завершения: 0

## 5. Vulture: исходный код

Команда: `vulture src vulture_whitelist.py `

```text

```

Код завершения: 0

## 6. Bandit: исходный код

Команда: `bandit -r src `

```text
[main]	INFO	profile include tests: None
[main]	INFO	profile exclude tests: None
[main]	INFO	cli include tests: None
[main]	INFO	cli exclude tests: None
[main]	INFO	running on Python 3.12.13
Run started:2026-12-06 15:39:19.609439+00:00

Test results:
	No issues identified.

Code scanned:
	Total lines of code: 766
	Total lines skipped (#nosec): 0
	Total potential issues skipped due to specifically being disabled (e.g., #nosec BXXX): 4

Run metrics:
	Total issues (by severity):
		Undefined: 0
		Low: 0
		Medium: 0
		High: 0
	Total issues (by confidence):
		Undefined: 0
		Low: 0
		Medium: 0
		High: 0
Files skipped (0):

```

Код завершения: 0

## Дополнительно: Vulture для тестов

Команда: `vulture tests vulture_tests_whitelist.py `

```text

```

Код завершения: 0

## Дополнительно: Bandit для тестов

Команда: `bandit -r tests -b bandit-tests-baseline.json `

```text
[main]	INFO	profile include tests: None
[main]	INFO	profile exclude tests: None
[main]	INFO	cli include tests: None
[main]	INFO	cli exclude tests: None
[main]	INFO	running on Python 3.12.13
Run started:2026-12-06 15:39:19.778656+00:00

Test results:
	No issues identified.

Code scanned:
	Total lines of code: 1613
	Total lines skipped (#nosec): 0
	Total potential issues skipped due to specifically being disabled (e.g., #nosec BXXX): 3

Run metrics:
	Total issues (by severity):
		Undefined: 0
		Low: 219
		Medium: 0
		High: 0
	Total issues (by confidence):
		Undefined: 0
		Low: 0
		Medium: 34
		High: 185
Files skipped (0):

```

Код завершения: 0

## Pytest

Команда: `pytest -q -p no:cacheprovider `

```text
........................................................................ [ 61%]
.............................................                            [100%]
117 passed in 6.33s

```

Код завершения: 0

</details>

## Сводка ранних запусков

Подробный вывод этих двух запусков не сохранился; ниже приведены только их ранее зафиксированные итоги.

- Pyrefly на исходном коде до исправления отступа: 39 ошибок и одно предупреждение. Полный сохранённый вывод после исправления отступа и до остальных изменений приведён выше.
- Bandit на исходных `tests/`: 182 замечания, из них 142 `B101`, 33 `B105`, по два `B110` и `B311`, по одному `B404`, `B603` и `B607`.

## Примеры дополнительных тестов до исправления

Примеры из вывода **до** исправления:

Булево значение `False` ошибочно принималось как номер сессии:

```text
> assert result.code == OperationResponse.INCORRECT_RESPONSE
E assert 0 == 4
```

При повторной регистрации клиент не сообщил ожидаемую ошибку:

```text
> with pytest.raises(OperationException) as exc_info:
E Failed: DID NOT RAISE <class 'ru.hse.OperationException.OperationException'>
```

Для числа `0` вместо успешного разбора вернулся код ошибки:

```text
> assert decoded.code == OperationResponse.SUCCEED
E assert 5 == 0
```

## Первый запуск GitHub Actions

[Запуск #1](https://github.com/UlyanaKozlova/task-6/actions/runs/47666917062): анализаторы завершились с кодом 0. Четыре системных теста получили `404` при запросе `/register`:

```text
4 failed, 112 passed in 8.52s
```

После исправления ожидания сервера все проверки и 117 тестов прошли локально.

## Bandit для итоговых тестов без baseline

При запуске `bandit -r tests` получен код 1. В выводе подсчитано 185 замечаний `B101` и 34 замечания `B105`, всего 219. Их причины и применение baseline описаны в основном отчёте.
