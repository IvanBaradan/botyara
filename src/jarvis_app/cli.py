from __future__ import annotations

import typer
from rich.console import Console

from .ai.llm_client import LLMClient, LLMUnavailableError
from .core.intent_router import IntentRouter
from .services.context import AppContext

cli = typer.Typer(help="Jarvis AI automation shell")
console = Console()


@cli.command()
def chat() -> None:
    """Interactive text chat useful on desktop."""
    router = IntentRouter(context=AppContext())
    console.print("[bold cyan]Jarvis готов слушать.[/]")
    while True:
        try:
            text = console.input("[green]Вы:[/] ")
        except (EOFError, KeyboardInterrupt):
            console.print("\n[bold]Пока![/]")
            return
        result = router.handle_user_input(text)
        console.print(f"[magenta]Jarvis:[/] {result.message}")


@cli.command()
def run(text: str) -> None:
    """Execute a single command (useful for scripting/testing)."""
    router = IntentRouter(context=AppContext())
    result = router.handle_user_input(text)
    status = "✅" if result.success else "⚠️"
    console.print(f"{status} {result.message}")


@cli.command()
def check_llm(text: str = "включи vpn") -> None:
    """Validate .env config and make a sample LLM planner call."""
    context = AppContext()
    client = LLMClient(context=context)
    if not client.enabled:
        console.print(
            "[red]OPENAI_API_KEY/OPENAI_BASE_URL не заданы. "
            "Скопируйте env.sample в .env и заполните ключи.[/]"
        )
        raise typer.Exit(code=1)

    console.print(
        "[bold]LLM config:[/] "
        f"model={context.llm.model}, base_url={context.llm.base_url}, temp={context.llm.temperature}"
    )
    try:
        plan = client.generate_plan(text)
    except LLMUnavailableError as exc:
        console.print(f"[red]LLM недоступен: {exc}[/]")
        raise typer.Exit(code=1)
    except Exception as exc:  # noqa: BLE001
        console.print(f"[red]Ошибка при вызове LLM: {exc}[/]")
        raise typer.Exit(code=1)

    console.print(
        "[green]План успешно получен:[/] "
        f"intent={plan.intent} payload={plan.payload}"
    )


def entrypoint() -> None:
    cli()

