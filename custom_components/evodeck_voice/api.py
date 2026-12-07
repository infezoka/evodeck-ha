from __future__ import annotations

import asyncio
from typing import Any

import aiohttp


class EvoDeckError(Exception):
    """Relay rejected a command or is unreachable."""


class EvoDeckClient:
    def __init__(
        self,
        session: aiohttp.ClientSession,
        base_url: str,
        site_id: str,
        ha_token: str,
    ) -> None:
        self._session = session
        self._base = base_url.rstrip("/")
        self.site_id = site_id
        self._token = ha_token

    async def command(
        self,
        command: str,
        *,
        confirm: bool = False,
        timeout: int = 8,
    ) -> dict[str, Any]:
        url = f"{self._base}/v1/voice/command"
        payload = {
            "command": command,
            "confirm": confirm,
            "timeout": timeout,
        }
        try:
            async with self._session.post(
                url,
                json=payload,
                headers={"X-Ha-Token": self._token},
                timeout=aiohttp.ClientTimeout(total=timeout + 6),
            ) as resp:
                data = await resp.json(content_type=None)
                if resp.status >= 400 or not data.get("ok"):
                    raise EvoDeckError(
                        data.get("message") or f"HTTP {resp.status}"
                    )
                return data
        except asyncio.TimeoutError as err:
            raise EvoDeckError("машина не ответила вовремя") from err
        except aiohttp.ClientError as err:
            raise EvoDeckError(f"сервер недоступен: {err}") from err

    async def validate(self) -> None:
        url = f"{self._base}/v1/voice/state"
        try:
            async with self._session.get(
                url,
                params={"site": self.site_id},
                headers={"X-Ha-Token": self._token},
                timeout=aiohttp.ClientTimeout(total=10),
            ) as resp:
                if resp.status != 200:
                    text = await resp.text()
                    raise EvoDeckError(f"HTTP {resp.status}: {text[:120]}")
        except aiohttp.ClientError as err:
            raise EvoDeckError(f"сервер недоступен: {err}") from err
