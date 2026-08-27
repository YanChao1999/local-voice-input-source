"""Keyboard-like output for transcribed text."""

from __future__ import annotations


class KeyboardOutput:
    """Paste text into the currently focused application."""

    def send(self, text: str) -> None:
        if not text:
            return
        try:
            import pyperclip
            from pynput.keyboard import Controller, Key
        except ImportError as exc:
            raise RuntimeError(
                "pyperclip and pynput are required to type transcribed text"
            ) from exc
        pyperclip.copy(text)
        Controller().press(Key.ctrl)
        Controller().press("v")
        Controller().release("v")
        Controller().release(Key.ctrl)
