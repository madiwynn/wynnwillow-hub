from __future__ import annotations

import click

from .config import AppConfig


@click.group()
def main() -> None:
    """
    Wynn & Willow Hub CLI

    This is a gentle command-line entry point.
    Right now it only has a couple of simple commands to show that
    the structure works. It is NOT a spiritual weapon or a high-stakes tool.
    """
    pass


@main.command()
def info() -> None:
    """
    Show basic hub information (where files would be stored, etc.).
    """
    cfg = AppConfig.load()
    click.echo("Wynn & Willow Hub")
    click.echo(f"- Environment: {cfg.env}")
    click.echo(f"- App directory: {cfg.app_dir}")


@main.command()
def daily_note() -> None:
    """
    Placeholder for a future 'daily note' or 'gratitude' tool.
    For now, it just prints a friendly message.
    """
    click.echo("This is where a gentle daily-note feature could live one day.")
    click.echo("For now, it simply shows that the CLI is wired up.")
