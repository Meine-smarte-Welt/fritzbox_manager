# SHA256 (Inhalt ab Zeile 2, d.h. dieser Datei ohne diese erste Zeile): 0cc9237cc4fb83063fe8c73131751669484b3d8733b79261343603a1a32c5de1
"""WebSocket-Schnittstelle für die Karte (subscribe / action)."""

from __future__ import annotations

from typing import Any

import voluptuous as vol

from homeassistant.components import websocket_api as ha_ws
from homeassistant.core import HomeAssistant, callback
from homeassistant.exceptions import HomeAssistantError

from .const import (
    ACTION_CHECK_UPDATE,
    ACTION_CLEAR_EVENTS,
    ACTION_BACKUP_CODE,
    ACTION_CANCEL_BACKUP,
    ACTION_CREATE_BACKUP,
    ACTION_REBOOT,
    ACTION_RECONNECT,
    ACTION_SET_OPTION,
    ACTION_SET_WLAN,
    ACTIONS,
    BACKUP_PASSWORD_MAX,
    DOMAIN,
    SETTABLE_OPTIONS,
    WS_ACTION,
    WS_SUBSCRIBE,
)


def async_register(hass: HomeAssistant) -> None:
    """Befehle registrieren (einmalig)."""
    ha_ws.async_register_command(hass, ws_subscribe)
    ha_ws.async_register_command(hass, ws_action)


def _manager(hass: HomeAssistant, connection: Any, msg: dict[str, Any]):
    from . import get_manager  # späte Einbindung: vermeidet den Import-Zirkel

    manager = get_manager(hass, msg.get("entry_id"))
    if manager is None:
        connection.send_error(msg["id"], ha_ws.ERR_NOT_FOUND, "Keine geladene FRITZ!Box gefunden.")
    return manager


@ha_ws.websocket_command(
    {
        vol.Required("type"): WS_SUBSCRIBE,
        vol.Optional("entry_id"): str,
    }
)
@ha_ws.async_response
async def ws_subscribe(hass: HomeAssistant, connection: Any, msg: dict[str, Any]) -> None:
    """Momentaufnahme senden und danach bei jeder Änderung erneut."""
    manager = _manager(hass, connection, msg)
    if manager is None:
        return
    is_admin = bool(connection.user and connection.user.is_admin)

    @callback
    def _send_snapshot() -> None:
        connection.send_message(
            ha_ws.event_message(
                msg["id"], {"type": "snapshot", "data": manager.snapshot(is_admin=is_admin)}
            )
        )

    @callback
    def _send_response(message: dict[str, Any]) -> None:
        connection.send_message(ha_ws.event_message(msg["id"], {"type": "response", **message}))

    unsub_data = manager.async_add_listener(_send_snapshot)
    unsub_response = manager.async_add_response_listener(_send_response)

    @callback
    def _unsubscribe() -> None:
        unsub_data()
        unsub_response()

    connection.subscriptions[msg["id"]] = _unsubscribe
    connection.send_result(msg["id"])
    _send_snapshot()


@ha_ws.require_admin
@ha_ws.websocket_command(
    {
        vol.Required("type"): WS_ACTION,
        vol.Optional("entry_id"): str,
        vol.Required("action"): vol.In(ACTIONS),
        # Bewusst kein Feld "id" oder "timeout" (kollidiert mit der Nachrichten-ID).
        vol.Optional("wlan"): vol.Match(r"^wlan[1-9]$"),
        vol.Optional("enabled"): bool,
        vol.Optional("option"): vol.In(SETTABLE_OPTIONS),
        vol.Optional("value"): vol.Any(bool, int, float),
        # Kennwort für das (experimentelle) Backup: wird nicht gespeichert oder protokolliert.
        vol.Optional("password"): vol.All(str, vol.Length(max=BACKUP_PASSWORD_MAX)),
        # Code der Authenticator-App: wird nur durchgereicht.
        vol.Optional("code"): vol.All(str, vol.Length(max=6)),
    }
)
@ha_ws.async_response
async def ws_action(hass: HomeAssistant, connection: Any, msg: dict[str, Any]) -> None:
    """Aktion ausführen (nur Administratoren). Langsame laufen im Hintergrund."""
    manager = _manager(hass, connection, msg)
    if manager is None:
        return
    action = msg["action"]
    try:
        if action == ACTION_SET_WLAN:
            wlan, enabled = msg.get("wlan"), msg.get("enabled")
            if wlan is None or enabled is None or manager.network(wlan) is None:
                raise HomeAssistantError("Unbekanntes WLAN-Netz oder fehlende Angabe.")
            manager.run_in_background(action, lambda: manager.async_set_wlan(wlan, enabled))
        elif action == ACTION_REBOOT:
            manager.run_in_background(action, manager.async_reboot)
        elif action == ACTION_RECONNECT:
            manager.run_in_background(action, manager.async_reconnect)
        elif action == ACTION_CHECK_UPDATE:
            manager.run_in_background(action, manager.async_check_update)
        elif action == ACTION_SET_OPTION:
            if "option" not in msg or "value" not in msg:
                raise HomeAssistantError("Option oder Wert fehlt.")
            manager.async_set_option(msg["option"], msg["value"])
            manager.respond(action)
        elif action == ACTION_CLEAR_EVENTS:
            manager.async_clear_log()
            manager.respond(action)
        elif action == ACTION_BACKUP_CODE:
            manager.async_submit_backup_code(msg.get("code"))
        elif action == ACTION_CANCEL_BACKUP:
            manager.async_cancel_backup()
        elif action == ACTION_CREATE_BACKUP:
            # Experimentell: ohne Hauptschalter und Backup-Schalter bleibt das Backend still.
            if not manager.backup_enabled:
                raise HomeAssistantError("Das Backup ist experimentell und nicht aktiviert.")
            password = msg.get("password")
            if not isinstance(password, str) or not password:
                raise HomeAssistantError("Bitte ein Kennwort für das Backup angeben.")
            manager.run_in_background(action, lambda: manager.async_create_backup(password))
    except HomeAssistantError as ex:
        connection.send_error(msg["id"], ha_ws.ERR_INVALID_FORMAT, str(ex))
        return
    connection.send_result(msg["id"], {"accepted": True, "domain": DOMAIN})
