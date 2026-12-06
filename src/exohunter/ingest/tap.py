"""Client TAP minimal (protocole IVOA standard), poli envers les archives (règle 4).

Requêtes asynchrones UWS : soumission, attente, récupération du VOTable brut.
Un délai minimal sépare deux requêtes ; les erreurs réseau et 5xx sont retentées
avec un recul exponentiel.
"""

from __future__ import annotations

import io
import threading
import time
from urllib.parse import urljoin

import httpx
from astropy.table import Table
from tenacity import (
    retry,
    retry_if_exception,
    stop_after_attempt,
    wait_exponential,
)

USER_AGENT = "exohunter/0.1 (research pipeline)"


class TapError(RuntimeError):
    """Requête TAP en erreur côté serveur."""


def retryable(exc: BaseException) -> bool:
    """Erreur réseau ou 5xx : on retente."""
    if isinstance(exc, httpx.TransportError):
        return True
    return isinstance(exc, httpx.HTTPStatusError) and exc.response.status_code >= 500


class Throttle:
    def __init__(self, min_interval_s: float) -> None:
        self.min_interval_s = min_interval_s
        self._last = 0.0
        self._lock = threading.Lock()

    def wait(self) -> None:
        """Espace les débuts de requête, y compris entre fils de téléchargement."""
        with self._lock:
            delta = time.monotonic() - self._last
            if delta < self.min_interval_s:
                time.sleep(self.min_interval_s - delta)
            self._last = time.monotonic()


class TapClient:
    def __init__(
        self,
        url: str,
        min_interval_s: float = 1.0,
        max_retries: int = 4,
        poll_s: float = 1.0,
        timeout_s: float = 600.0,
    ) -> None:
        self.url = url.rstrip("/")
        self.throttle = Throttle(min_interval_s)
        self.max_retries = max_retries
        self.poll_s = poll_s
        self.timeout_s = timeout_s
        self._http = httpx.Client(
            headers={"User-Agent": USER_AGENT}, timeout=60.0, follow_redirects=False
        )

    def close(self) -> None:
        self._http.close()

    def _request(self, method: str, url: str, **kwargs: object) -> httpx.Response:
        @retry(
            retry=retry_if_exception(retryable),
            stop=stop_after_attempt(self.max_retries),
            wait=wait_exponential(multiplier=2, max=60),
            reraise=True,
        )
        def call() -> httpx.Response:
            self.throttle.wait()
            resp = self._http.request(method, url, **kwargs)  # type: ignore[arg-type]
            if resp.status_code >= 400:
                resp.raise_for_status()
            return resp

        return call()

    def run_async(self, adql: str, fmt: str = "votable") -> bytes:
        """Exécute une requête ADQL et rend le VOTable brut renvoyé par l'archive."""
        resp = self._request(
            "POST",
            f"{self.url}/async",
            data={
                "REQUEST": "doQuery",
                "LANG": "ADQL",
                "FORMAT": fmt,
                "QUERY": adql,
                "PHASE": "RUN",
            },
        )
        location = resp.headers.get("Location")
        if resp.status_code not in (200, 201, 303) or not location:
            raise TapError(f"Soumission TAP inattendue (HTTP {resp.status_code})")
        job_url = urljoin(f"{self.url}/async/", location)

        deadline = time.monotonic() + self.timeout_s
        delay = self.poll_s
        while True:
            phase = self._request("GET", f"{job_url}/phase").text.strip().upper()
            if phase == "COMPLETED":
                break
            if phase in ("ERROR", "ABORTED"):
                detail = self._request("GET", f"{job_url}/error").text[:2000]
                raise TapError(f"Requête TAP {phase} : {detail}")
            if time.monotonic() > deadline:
                raise TapError(f"Requête TAP toujours {phase} après {self.timeout_s} s")
            time.sleep(delay)
            delay = min(delay * 1.5, 15.0)

        result = self._request("GET", f"{job_url}/results/result", follow_redirects=True)
        return result.content


def votable_to_table(data: bytes) -> Table:
    """Lit un VOTable ; noms de colonnes en minuscules (l'archive ESA renvoie p. ex. SOURCE_ID)."""
    table = Table.read(io.BytesIO(data), format="votable")
    for name in table.colnames:
        if name != name.lower():
            table.rename_column(name, name.lower())
    return table


def adql_quote(value: str) -> str:
    return "'" + value.replace("'", "''") + "'"
