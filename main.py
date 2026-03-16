# pyright: reportMissingTypeStubs=false, reportWildcardImportFromLibrary=false, reportUnknownVariableType=false, reportUnknownMemberType=false, reportUnknownArgumentType=false, reportUnknownParameterType=false, reportUnknownLambdaType=false, reportUntypedFunctionDecorator=false
from fasthtml.common import *

(
    app,
    rt,
) = fast_app()

tab_counts: dict[str, int] = {}


@rt("/")
def get():
    return Div(
        Script("""
            if (!sessionStorage.getItem('tabId')) {
                sessionStorage.setItem('tabId', crypto.randomUUID());
            }
        """),
        P(
            "Hello World ! ! !",
        ),
        P(
            "Count: 0",
            id="count-p",
            hx_get="/increment",
            hx_vals="js:{tabId: sessionStorage.getItem('tabId')}",
            hx_swap="outerHTML",
        ),
        # hx_get="/change",
    )


@rt("/change")
def change():
    return P(
        "Foo Bar Cat",
    )

@rt("/increment")
def increment(tabId: str):
    tab_counts[tabId] = tab_counts.get(tabId, 0) + 1
    return P(
        f"Count: {tab_counts[tabId]}",
        id="count-p",
        hx_get="/increment",
        hx_vals="js:{tabId: sessionStorage.getItem('tabId')}",
        hx_swap="outerHTML",
    )

serve()
